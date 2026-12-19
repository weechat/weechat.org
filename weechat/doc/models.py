# SPDX-FileCopyrightText: 2003-2026 Sébastien Helleu <flashcode@flashtux.org>
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""Models for "doc" menu."""

from decimal import Decimal
from functools import cached_property
from typing import ClassVar

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models.signals import post_save
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.utils.translation import gettext, gettext_noop

from weechat.common.cvss import CVSS3, CVSS4, CVSSError
from weechat.common.i18n import i18n_autogen
from weechat.common.models import Project
from weechat.common.tracker import (
    commits_links,
    repo_link_release,
    tracker_links,
)
from weechat.common.utils import version_to_list
from weechat.download.models import Release

URL_CVE = {
    'MITRE': 'https://cve.mitre.org/cgi-bin/cvename.cgi?name=%(cve)s',
    'NVD': 'https://nvd.nist.gov/vuln/detail/%(cve)s',
}

URL_CVSS_VECTOR = {
    '3': (
        'https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?'
        'vector=%(vector)s&version=%(version)s'
    ),
    '4': (
        'https://nvd.nist.gov/vuln-metrics/cvss/v4-calculator?'
        'vector=%(vector)s&version=%(version)s'
    ),
}

CVSS_DEFAULT_VERSION = '3.1'

URL_CWE = 'https://cwe.mitre.org/data/definitions/%(cwe)s.html'

SECURITY_SEVERITIES = (
    # Translators: this is a severity level for a security vulnerability
    (0, gettext_noop('none')),
    # Translators: this is a severity level for a security vulnerability
    (1, gettext_noop('low')),
    # Translators: this is a severity level for a security vulnerability
    (2, gettext_noop('medium')),
    # Translators: this is a severity level for a security vulnerability
    (3, gettext_noop('high')),
    # Translators: this is a severity level for a security vulnerability
    (4, gettext_noop('critical')),
)


def get_severity(score):
    """Get severity (integer from 0 to 4) from score."""
    for i, limit in enumerate([0, 3.9, 6.9, 8.9, 10.0]):
        if score <= limit:
            return i
    return 0


def parse_cvss_vector(vector):
    """
    Return a tuple (version, vector) with the CVSS version and vector
    without the version prefix.

    The vector can start with the version (e.g. "CVSS:4.0/AV:N/...");
    if not, the default version (3.1) is used.
    """
    vector = vector.strip()
    if vector.startswith('CVSS:'):
        version, _, vector = vector[5:].partition('/')
        return version, vector
    return CVSS_DEFAULT_VERSION, vector


def get_cvss_score(vector):
    """
    Return the CVSS base score (Decimal) computed from a vector.

    Raise ValueError if the vector or its version is invalid.
    """
    version, vector = parse_cvss_vector(vector)
    cvss_classes = {'3': CVSS3, '4': CVSS4}
    cvss_class = cvss_classes.get(version.split('.')[0])
    if not cvss_class:
        raise ValueError(f'unsupported CVSS version: {version}')
    try:
        score = cvss_class(f'CVSS:{version}/{vector}').base_score
    except CVSSError as exc:
        raise ValueError(str(exc)) from exc
    return Decimal(f'{score:.1f}')


def validate_cvss_vector(value):
    """Validate a CVSS vector."""
    try:
        get_cvss_score(value)
    except ValueError as exc:
        raise ValidationError(f'Invalid CVSS vector: {exc}') from exc


def get_score_bar(score):
    """Return score bar."""
    score = round(score)
    content = []
    content.append(
        '<div class="d-inline-flex align-middle severity-flex">'
    )
    for i in range(10):
        severity = get_severity(i + 1)
        css_class = f' severity{severity}' if i < score else ''
        content.append(
            f'<div class="flex-fill severity{css_class}"></div>'
        )
    content.append('</div>')
    return ''.join(content)


def get_security_list_by_release(project='weechat'):
    """Get list of security issues by version."""
    security_list = (Security.objects.all()
                     .filter(
                         project__name=project,
                         project__visible=1,
                         visible=1,
                     )
                     .order_by('-date'))
    security_list_by_release = {}
    release_list = (Release.objects
                    .filter(
                        project__name=project,
                        project__visible=1,
                    )
                    .exclude(version='devel')
                    .exclude(version='stable')
                    .order_by('-date'))
    for release in release_list:
        if not release.is_released:
            continue
        security_list_by_release[release] = [
            security for security in security_list
            if security.is_affecting_release(release)
        ]
    return security_list_by_release


class Language(models.Model):
    """A language with at least one translated doc."""
    LANG_I18N: ClassVar[dict] = {
        'cs': gettext_noop('Czech'),
        'de': gettext_noop('German'),
        'en': gettext_noop('English'),
        'es': gettext_noop('Spanish'),
        'fr': gettext_noop('French'),
        'hu': gettext_noop('Hungarian'),
        'it': gettext_noop('Italian'),
        'ja': gettext_noop('Japanese'),
        'pl': gettext_noop('Polish'),
        'pt': gettext_noop('Portuguese'),
        'pt_BR': gettext_noop('Portuguese (Brazil)'),
        'ru': gettext_noop('Russian'),
        'sr': gettext_noop('Serbian'),
        'tr': gettext_noop('Turkish'),
    }
    id = models.AutoField(primary_key=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    lang = models.CharField(max_length=8)
    priority = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.lang} ({self.priority})'

    def lang_i18n(self):
        """Return the translated language."""
        return gettext(self.LANG_I18N[self.lang])

    class Meta:
        ordering = ('priority',)


class Version(models.Model):
    """A version for docs."""
    version = models.CharField(max_length=32, primary_key=True)
    priority = models.IntegerField(default=0)
    directory = models.CharField(max_length=256, blank=True)

    def __str__(self):
        return self.version

    class Meta:
        ordering = ('priority',)


class Doc(models.Model):
    """A WeeChat document file."""
    id = models.AutoField(primary_key=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    version = models.ForeignKey(Version, on_delete=models.CASCADE)
    name = models.CharField(max_length=64)
    description = models.CharField(max_length=256, blank=True)
    url = models.CharField(max_length=512, blank=True)
    devel = models.BooleanField(default=False)
    priority = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.name} ({self.version}, {self.priority})'

    def description_i18n(self):
        """Return the translated description with fallback to name if not set."""
        return gettext(self.description) if self.description else self.name

    class Meta:
        ordering = ('priority',)


class Security(models.Model):
    """A security vulnerability in WeeChat."""
    id = models.AutoField(primary_key=True)
    visible = models.BooleanField(default=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    date = models.DateTimeField()
    wsa = models.CharField(max_length=64)
    cve = models.CharField(max_length=64, blank=True)
    cwe_id = models.IntegerField(default=0)
    cwe_text = models.CharField(max_length=256)
    cvss_vector = models.CharField(
        max_length=256,
        validators=[validate_cvss_vector],
    )
    tracker = models.CharField(max_length=64, blank=True)
    affected = models.CharField(max_length=64, blank=True)
    fixed = models.CharField(max_length=32, blank=True)
    release_date = models.DateField(blank=True, null=True)
    commits = models.CharField(max_length=1024, blank=True)
    scope = models.CharField(max_length=64)
    issue = models.TextField()
    description = models.TextField()
    mitigation = models.TextField(blank=True)
    credit = models.TextField(blank=True)

    def __str__(self):
        hidden = '' if self.visible else ' [HIDDEN]'
        return (
            f'{self.wsa}: [{self.scope}] {self.issue} ({self.release_date})'
            f'{hidden}'
        )

    def cve_valid(self):
        """Return True if the CVE is a valid CVE id."""
        return self.cve.startswith('CVE')

    def cve_links(self):
        """Return URLs for the CVE."""
        if not self.cve_valid():
            return {}
        return {
            name: url % {'cve': self.cve}
            for name, url in URL_CVE.items()
        }

    def cve_i18n(self):
        """Return CVE to display in detailed info."""
        if not self.cve:
            not_avail = gettext('Not available')
            return format_html('<span class="text-muted">{}</span>', not_avail)
        if self.cve_valid():
            return self.cve
        return gettext('Pending')

    def cwe_i18n(self):
        """Return the translated vulnerability type."""
        if self.cwe_text:
            return gettext(self.cwe_text)
        return ''

    def url_cwe(self):
        """Return URL to CWE detail."""
        if self.cwe_id > 0:
            return URL_CWE % {'cwe': self.cwe_id}
        return ''

    @cached_property
    def cvss_score(self):
        """Return CVSS base score computed from the CVSS vector."""
        try:
            return get_cvss_score(self.cvss_vector)
        except ValueError:
            return Decimal('0.0')

    def url_cvss_vector(self):
        """Return URL to CVSS vector detail."""
        if not self.cvss_vector:
            return ''
        version, vector = parse_cvss_vector(self.cvss_vector)
        url = URL_CVSS_VECTOR.get(version.split('.')[0])
        if not url:
            return ''
        return url % {'vector': vector, 'version': version}

    def url_tracker(self):
        """Return URL with links to tracker items."""
        return mark_safe(tracker_links(self.tracker))

    def severity_index(self):
        """Return severity index based on CVSS score."""
        return get_severity(self.cvss_score)

    def severity_i18n(self):
        """Return translated severity based on CVSS score."""
        text = dict(SECURITY_SEVERITIES).get(self.severity_index(), '')
        return gettext(text) if text else ''

    def score_bar(self):
        """Return HTML code with score bar."""
        return mark_safe(get_score_bar(self.cvss_score))

    def affected_html(self):
        """Return list of affected versions, as HTML."""
        list_affected = []
        for version in self.affected.split(','):
            if '-' in version:
                version1, version2 = version.split('-', 1)
                list_affected.append(f'{version1} → {version2}')
            else:
                list_affected.append(version)
        return mark_safe(', '.join(list_affected))

    def fixed_html(self):
        """Return fixed version, as HTML."""
        return format_html('<span class="text-success fw-bold">{}</span>',
                           self.fixed)

    def url_commits(self):
        """Return URL(s) with links to commits, as HTML."""
        return commits_links(self.commits)

    def scope_i18n(self):
        """Return the translated scope."""
        if self.scope:
            return gettext(self.scope)
        return ''

    def issue_i18n(self):
        """Return the translated issue."""
        if self.issue:
            return gettext(self.issue)
        return ''

    def description_i18n(self):
        """Return the translated description."""
        if self.description:
            return mark_safe(gettext(self.description.replace('\r\n', '\n')))
        return ''

    def mitigation_i18n(self):
        """Return translated mitigation."""
        if self.mitigation:
            return mark_safe(gettext(self.mitigation.replace('\r\n', '\n')))
        return ''

    def credit_html(self):
        """Return the credit as HTML."""
        return mark_safe(self.credit)

    def link_changelog(self):
        """Return the link to the ChangeLog for the fixed version."""
        if not self.fixed:
            return '#'
        if version_to_list(self.fixed) >= [4, 4]:
            # version ≥ 4.4.0: link to release on GitHub
            return repo_link_release(self.project.name, self.fixed)
        # version < 4.4.0: link to ChangeLog-x.y.z.html
        filename = f'ChangeLog-{self.fixed}.html'
        return f'/files/doc/{self.project.name}/{filename}'

    def is_affecting_release(self, release):
        """Return True if the Security issue is affecting the Release."""
        version_list = version_to_list(release.version)
        for version in self.affected.split(','):
            if '-' in version:
                version1, version2 = version.split('-', 1)
                version1 = version_to_list(version1)
                version2 = version_to_list(version2)
                if version1 <= version_list <= version2:
                    return True
            else:
                if version_list == version_to_list(version):
                    return True
        return False

    class Meta:
        ordering = ('-date',)


def handler_doc_saved(sender, **kwargs):
    """Write file _i18n_doc.py with docs to translate."""
    strings = []
    for doc in Doc.objects.order_by('name'):
        if doc.description:
            strings.append(doc.description)
    i18n_autogen('doc', 'doc', strings)


def handler_security_saved(sender, **kwargs):
    """Write file _i18n_security.py with security issues to translate."""
    wsa_by_string = {}
    for security in Security.objects.filter(visible=1).order_by('-date'):
        fields = (
            security.cwe_text,
            security.scope,
            security.issue,
            security.description,
            security.mitigation,
        )
        for field in fields:
            if field:
                wsa_list = wsa_by_string.setdefault(field, [])
                if security.wsa not in wsa_list:
                    wsa_list.append(security.wsa)
    strings = [
        (string, ', '.join(wsa_list))
        for string, wsa_list in wsa_by_string.items()
    ]
    i18n_autogen('doc', 'security', strings)


post_save.connect(handler_doc_saved, sender=Doc)
post_save.connect(handler_security_saved, sender=Security)
