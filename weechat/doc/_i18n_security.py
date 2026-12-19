# This file is auto-generated after changes in database, DO NOT EDIT!

"""Translations for doc/security."""

from django.utils.translation import gettext_noop


def __i18n_doc_security():
    """Translations for doc/security."""
    # Translators: WSA-2025-6
    gettext_noop("A buffer overflow happens in base 32 encoding in evaluated expressions, where padding is made in the resulting string.")
    # Translators: WSA-2020-3
    gettext_noop("A buffer overflow happens when a new IRC message 005 is received with longer nick prefixes.\n<br>\nNote: a \"normal\" IRC server should not send again a message 005 with new nick prefixes, so the problem should be limited to malicious IRC servers.")
    # Translators: WSA-2012-1
    gettext_noop("A buffer overflow happens when decoding some IRC colors in strings.")
    # Translators: WSA-2004-1
    gettext_noop("A buffer overflows happens in build of strings in different places.")
    # Translators: WSA-2025-8
    gettext_noop("A crash happens when decoding a malformed HTTP message in relay plugin, protocol \"api\".\n<br>\nThis happens even if the client is not authenticated, the HTTP message is parsed before the authentication.")
    # Translators: WSA-2021-1
    gettext_noop("A crash happens when decoding a malformed websocket frame in relay plugin.\n<br>\nThis happens even if a password is set in relay plugin, the malformed websocket frame can be received before the authentication of the client.")
    # Translators: WSA-2009-1
    gettext_noop("A crash happens when receiving some WeeChat internal color codes in IRC messages.")
    # Translators: WSA-2026-14
    gettext_noop("A malicious (or compromised) relay remote can send a \"buffer_closed\" event with an array, causing a use-after-free (read and write) followed by a double free, in the relay plugin.\n<br>\nNote: if the remote is a trusted WeeChat, the problem does not happen, as WeeChat itself never sends an array in the \"buffer_closed\" event.")
    # Translators: WSA-2026-10
    gettext_noop("A malicious client could authenticate on the relay, with protocol \"api\" or \"weechat\", without giving the password configured in WeeChat.")
    # Translators: WSA-2026-12
    gettext_noop("A stack buffer overflow happens when building a JOIN command with a lot of channel and keys.")
    # Translators: WSA-2012-2, WSA-2006-1
    gettext_noop("API")
    # Translators: WSA-2026-2
    gettext_noop("API, Relay")
    # Translators: WSA-2017-2, WSA-2013-3, WSA-2013-2, WSA-2013-1, WSA-2006-1
    gettext_noop("Access of uninitialized pointer")
    # Translators: WSA-2022-1
    gettext_noop("After changing options <code>weechat.network.gnutls_ca_system</code> or <code>weechat.network.gnutls_ca_user</code>, you must restart WeeChat.")
    # Translators: WSA-2022-1
    gettext_noop("After changing the options <code>weechat.network.gnutls_ca_system</code> or <code>weechat.network.gnutls_ca_user</code>, the TLS verification function is lost.\n<br>\nConsequently, any connection to a server with TLS is made without verifying the certificate, which could lead to a man-in-the-middle attack.\n<br>\nConnection to IRC servers with TLS is affected, as well as any connection a server made by a plugin or a script using the function hook_connect.")
    # Translators: WSA-2026-34, WSA-2026-32, WSA-2026-27
    gettext_noop("Allocation of Resources Without Limits or Throttling")
    # Translators: WSA-2026-14
    gettext_noop("Always connect to a trusted WeeChat remote.")
    # Translators: WSA-2026-7
    gettext_noop("An empty line received in Xfer chat (DCC chat) causes a read before the beginning of a buffer.\n<br>\nThis can lead to a crash of WeeChat.")
    # Translators: WSA-2024-1
    gettext_noop("An integer overflow can happen when looping over items in a list.\n<br>\nThis can only happen in rare conditions on 32 and 64-bit systems, as the list must contain more than 2,147,483,647 elements.\n<br>\nOn 16-bit systems, this happens with a list that contains more than 32,767 elements.")
    # Translators: WSA-2025-1
    gettext_noop("An integer overflow happens when using numbers with 9 or more decimals in calculation of expression, for example: <code>/eval -n ${calc:0.123456789}</code>.")
    # Translators: WSA-2025-2
    gettext_noop("An integer overflow may happen in base32 encode/decode functions.")
    # Translators: WSA-2026-10
    gettext_noop("Authentication Bypass Using an Alternate Path or Channel")
    # Translators: WSA-2026-10
    gettext_noop("Authentication bypass in Relay plugin, protocols \"api\" and \"weechat\".")
    # Translators: WSA-2025-6
    gettext_noop("Buffer overflow in base 32 encoding in evaluated expressions.")
    # Translators: WSA-2026-8
    gettext_noop("Buffer overflow in dump of Relay data.")
    # Translators: WSA-2025-4
    gettext_noop("Buffer overflow in function util_parse_time when the received date/time has no date and a length of 117 or more chars.\n<br>\nIt can be an issue in IRC plugin, where the \"time\" tag received in IRC messages is parsed using this function.")
    # Translators: WSA-2025-4
    gettext_noop("Buffer overflow in parsing of date/time.")
    # Translators: WSA-2025-7
    gettext_noop("Buffer overflow in range of chars in evaluated expressions.")
    # Translators: WSA-2025-5
    gettext_noop("Buffer overflow in syntax highlighting of evaluated expressions.")
    # Translators: WSA-2020-1
    gettext_noop("Buffer overflow on malformed IRC message 324 (channel mode).")
    # Translators: WSA-2020-3
    gettext_noop("Buffer overflow on new IRC message 005 with nick prefixes.")
    # Translators: WSA-2026-5, WSA-2017-1
    gettext_noop("Buffer overflow when receiving a DCC file.")
    # Translators: WSA-2026-7
    gettext_noop("Buffer overflow when receiving a line in a Xfer chat (DCC chat) buffer.")
    # Translators: WSA-2020-1
    gettext_noop("Buffer overflow when receiving a malformed IRC message 324 (channel mode).")
    # Translators: WSA-2026-5, WSA-2017-1
    gettext_noop("Buffer overflow when removing quotes in DCC filename.")
    # Translators: WSA-2004-1
    gettext_noop("Buffer overflows in build of strings.")
    # Translators: WSA-2026-31
    gettext_noop("Bypass of TOTP and denial of service with invalid TOTP received from a relay client.")
    # Translators: WSA-2026-17
    gettext_noop("Bypass of user authorization for start of DCC file transfer.")
    # Translators: WSA-2026-23, WSA-2025-7, WSA-2025-6, WSA-2025-5, WSA-2025-4, WSA-2025-3, WSA-2025-2, WSA-2025-1
    gettext_noop("Core")
    # Translators: WSA-2004-1
    gettext_noop("Core, IRC")
    # Translators: WSA-2024-1
    gettext_noop("Core, Plugins")
    # Translators: WSA-2006-1
    gettext_noop("Crash in API function infobar_printf.")
    # Translators: WSA-2013-3
    gettext_noop("Crash on IRC commands sent via Relay.")
    # Translators: WSA-2025-8
    gettext_noop("Crash on malformed HTTP message in relay plugin, protocol \"api\".")
    # Translators: WSA-2020-2
    gettext_noop("Crash on malformed IRC message 352 (WHO).")
    # Translators: WSA-2021-1
    gettext_noop("Crash on malformed websocket frame in relay plugin.")
    # Translators: WSA-2013-1
    gettext_noop("Crash on nicks monitored with /notify.")
    # Translators: WSA-2013-2
    gettext_noop("Crash on send of unknown commands to IRC server.")
    # Translators: WSA-2012-1
    gettext_noop("Crash when decoding IRC colors.")
    # Translators: WSA-2009-1
    gettext_noop("Crash when receiving WeeChat color codes in IRC messages.")
    # Translators: WSA-2020-2
    gettext_noop("Crash when receiving a malformed IRC message 352 (WHO).")
    # Translators: WSA-2017-2
    gettext_noop("Date/time conversion specifiers are expanded after replacing buffer local variables in name of log files. In some cases, this can lead to an error in function strftime and a crash caused by the use of an uninitialized buffer.")
    # Translators: WSA-2026-27
    gettext_noop("Denial of service with huge IRC messages received from a relay client.")
    # Translators: WSA-2026-32
    gettext_noop("Denial of service with many passwords in command init received from a relay client.")
    # Translators: WSA-2026-13
    gettext_noop("Disable batch capability: <code>/set irc.server_default.capabilities \"*,!batch\"</code>.")
    # Translators: WSA-2026-23
    gettext_noop("Do not use charset TSCII for decoding: check option <code>charset.default.decode</code> and the options in section \"decode\" of charset plugin, see: <code>/help charset</code>.")
    # Translators: WSA-2026-8
    gettext_noop("Do not use command <code>/debug dump</code>.")
    # Translators: WSA-2013-1
    gettext_noop("Do not use command <code>/notify</code> with nicks containing formatting chars like \"%\".")
    # Translators: WSA-2011-1
    gettext_noop("Due to insufficient check of TLS certificate in IRC plugin, man-in-the-middle attackers can spoof a server via an arbitrary certificate.")
    # Translators: WSA-2026-25
    gettext_noop("Evaluation of untrusted strings received from the IRC server or an IRC URL.")
    # Translators: WSA-2026-23
    gettext_noop("Heap buffer overflow in charset conversion.")
    # Translators: WSA-2026-21
    gettext_noop("Heap buffer overflow in nick prefixes after a reconnection.")
    # Translators: WSA-2026-22
    gettext_noop("Heap buffer overflow in path of hdata sent to clients with \"weechat\" protocol.")
    # Translators: WSA-2026-23, WSA-2026-22
    gettext_noop("Heap-based Buffer Overflow")
    # Translators: WSA-2026-33, WSA-2026-26, WSA-2026-25, WSA-2026-21, WSA-2026-13, WSA-2026-12, WSA-2026-5, WSA-2026-3, WSA-2020-3, WSA-2020-2, WSA-2020-1, WSA-2017-1, WSA-2013-2, WSA-2013-1, WSA-2012-1, WSA-2011-1, WSA-2009-1
    gettext_noop("IRC")
    # Translators: WSA-2022-1
    gettext_noop("IRC, Plugins")
    # Translators: WSA-2026-31, WSA-2026-26
    gettext_noop("Improper Authentication")
    # Translators: WSA-2026-1
    gettext_noop("Improper Handling of Highly Compressed Data (Data Amplification)")
    # Translators: WSA-2026-33, WSA-2026-28
    gettext_noop("Improper Input Validation")
    # Translators: WSA-2026-15, WSA-2026-11, WSA-2026-6
    gettext_noop("Improper Limitation of a Pathname to a Restricted Directory (\"Path Traversal\")")
    # Translators: WSA-2026-25
    gettext_noop("Improper Neutralization of Special Elements used in an Expression Language Statement")
    # Translators: WSA-2026-35
    gettext_noop("Improper Validation of Array Index")
    # Translators: WSA-2022-1, WSA-2011-1
    gettext_noop("Improper certificate validation")
    # Translators: WSA-2012-2
    gettext_noop("Improper input validation")
    # Translators: WSA-2026-30
    gettext_noop("Incoming files and chats auto-accepted from a nick on the wrong server.")
    # Translators: WSA-2026-17
    gettext_noop("Incorrect Authorization")
    # Translators: WSA-2026-30
    gettext_noop("Incorrect Comparison")
    # Translators: WSA-2025-3, WSA-2025-2, WSA-2025-1, WSA-2024-1
    gettext_noop("Integer Overflow or Wraparound")
    # Translators: WSA-2025-3
    gettext_noop("Integer overflow happens in conversion of a version as string to an integer number, if the version is greater than 0x7FFFFFFF (127.255.255.255), so if the version is at least 0x80000000 (128.0.0.0).")
    # Translators: WSA-2025-2
    gettext_noop("Integer overflow in base32 decode/encode functions.")
    # Translators: WSA-2025-3
    gettext_noop("Integer overflow in conversion of version to an integer number.")
    # Translators: WSA-2024-1
    gettext_noop("Integer overflow in loops on lists.")
    # Translators: WSA-2025-1
    gettext_noop("Integer overflow with decimal numbers in calculation of expression.")
    # Translators: WSA-2026-11, WSA-2017-2
    gettext_noop("Logger")
    # Translators: WSA-2026-24, WSA-2026-20, WSA-2026-19, WSA-2026-18, WSA-2026-16, WSA-2026-4, WSA-2026-3
    gettext_noop("Memory Allocation with Excessive Size Value")
    # Translators: WSA-2026-9
    gettext_noop("Memory leak in API relay, endpoint \"handshake\".")
    # Translators: WSA-2026-9
    gettext_noop("Missing Release of Memory after Effective Lifetime")
    # Translators: WSA-2026-29
    gettext_noop("Missing check of the number of hash iterations received from a remote relay.")
    # Translators: WSA-2026-26
    gettext_noop("Missing checks in SASL authentication with SCRAM mechanisms.")
    # Translators: WSA-2026-28
    gettext_noop("Missing checks of the resume position received in DCC RESUME and DCC ACCEPT.")
    # Translators: WSA-2026-19
    gettext_noop("Missing rejection of invalid websocket frames.")
    # Translators: WSA-2026-24
    gettext_noop("Missing size limit for HTTP headers received from a client.")
    # Translators: WSA-2026-1
    gettext_noop("Missing size limit for the decompressed websocket frame in relay plugin, protocol \"api\".")
    # Translators: WSA-2026-4
    gettext_noop("Missing size limit for the received websocket frame, HTTP message and HTTP body.")
    # Translators: WSA-2026-3
    gettext_noop("Missing size limit for the unterminated IRC message or isupport value (message 005).")
    # Translators: WSA-2026-18
    gettext_noop("Missing size limit for the unterminated Relay text message received from a client.")
    # Translators: WSA-2026-16
    gettext_noop("Missing size limit for the unterminated Xfer chat message.")
    # Translators: WSA-2026-20
    gettext_noop("Missing size limit of data queued for sending to clients.")
    # Translators: WSA-2025-8
    gettext_noop("NULL Pointer Dereference")
    # Translators: WSA-2026-2
    gettext_noop("Non-constant time password/hash comparison.")
    # Translators: WSA-2026-2
    gettext_noop("Observable Timing Discrepancy")
    # Translators: WSA-2026-8, WSA-2026-7, WSA-2026-5, WSA-2025-7, WSA-2025-5, WSA-2021-1, WSA-2020-2, WSA-2009-1
    gettext_noop("Out-of-bounds read")
    # Translators: WSA-2026-21, WSA-2025-6, WSA-2025-4, WSA-2020-3, WSA-2020-1, WSA-2017-1, WSA-2012-1, WSA-2004-1
    gettext_noop("Out-of-bounds write")
    # Translators: WSA-2011-1
    gettext_noop("Possible man-in-the-middle attack in TLS connection to IRC server.")
    # Translators: WSA-2022-1
    gettext_noop("Possible man-in-the-middle attack in TLS connection to servers.")
    # Translators: WSA-2026-35, WSA-2026-32, WSA-2026-31, WSA-2026-29, WSA-2026-27, WSA-2026-24, WSA-2026-22, WSA-2026-20, WSA-2026-19, WSA-2026-18, WSA-2026-14, WSA-2026-10, WSA-2026-9, WSA-2026-8, WSA-2026-4, WSA-2026-1, WSA-2025-8, WSA-2021-1, WSA-2013-3
    gettext_noop("Relay")
    # Translators: WSA-2012-2
    gettext_noop("Remote execution of commands via scripts.")
    # Translators: WSA-2012-2
    gettext_noop("Remove/unload all scripts calling the API function hook_process.")
    # Translators: WSA-2006-1
    gettext_noop("Remove/unload all scripts calling the API function infobar_printf.")
    # Translators: WSA-2026-33
    gettext_noop("Sender of IRC message removed with an incomplete WeeChat color code in a message tag.")
    # Translators: WSA-2026-25
    gettext_noop("Some values coming from untrusted sources are evaluated, so a string like <code>${...}</code> in these values is replaced by the evaluated expression, for example secured data (<code>${sec.data.xxx}</code>), an environment variable (<code>${env:XXX}</code>) or the result of other expressions.\n<br>\nThis happens in the following cases:\n<ul>\n  <li>Channel names saved automatically in server option <code>autojoin</code> when the option <code>autojoin_dynamic</code> is enabled (WeeChat ≥ 3.5): a channel name may come from the server, for example a channel forward with numeric 470; the channel name is evaluated when the server option <code>autojoin</code> is used.</li>\n  <li>Server options <code>addresses</code>, <code>nicks</code>, <code>password</code> and <code>autojoin</code> set from an IRC URL (<code>irc://...</code>) given on command line or with command <code>/connect</code> (WeeChat ≥ 0.4.2): the URL may be untrusted, for example when WeeChat is the handler of <code>irc://</code> links.</li>\n  <li>Variables <code>$nick</code>, <code>$channel</code> and <code>$server</code> in commands <code>/allchan</code>, <code>/allpv</code> and <code>/allserv</code> (WeeChat ≥ 3.0): they are replaced before the command is evaluated, and nick and channel names come from the server.</li>\n</ul>\nA malicious IRC server, or any user able to forward a channel or to send a private message, could disclose secured data (for example passwords) or environment variables, sent back to the server in a JOIN or another command, or cause high CPU and memory usage with expressions like <code>${repeat:...}</code>.")
    # Translators: WSA-2026-12
    gettext_noop("Stack buffer overflow when building a JOIN command with channel keys.")
    # Translators: WSA-2026-12
    gettext_noop("Stack-based Buffer Overflow")
    # Translators: WSA-2006-1
    gettext_noop("Strings are built with uncontrolled format in API function infobar_printf.")
    # Translators: WSA-2013-3
    gettext_noop("Strings are built with uncontrolled format when IRC commands are redirected by relay plugin. If the output or redirected command contains formatting chars like \"%\", this can lead to a crash of WeeChat.")
    # Translators: WSA-2013-1
    gettext_noop("Strings are built with uncontrolled format when nicks containing \"%\" are monitored with command <code>/notify</code>.")
    # Translators: WSA-2013-2
    gettext_noop("Strings are built with uncontrolled format when unknown IRC commands are sent to server, if option <code>irc.network.send_unknown_commands</code> is enabled.")
    # Translators: WSA-2026-33
    gettext_noop("The IRC plugin removes WeeChat color codes from messages received from the server, before parsing them.\n<br>\nWhen a WeeChat color code is incomplete, the chars that follow it are removed too, even if they are not part of the color code.\n<br>\nWith the capability <code>message-tags</code> (enabled by default), any user can send a message with a client tag ending with such a code.\n<br>\nIf the server relays this tag, the space and colon before the sender are removed: the message is displayed as if it was sent by the server, which can be used for phishing.\n<br>\nWith the fix, only the valid part of a WeeChat color code is removed, and the next chars are kept.")
    # Translators: WSA-2026-9
    gettext_noop("The messages received on \"handshake\" endpoint, which does not require authentication, are not freed if the content is not a JSON object (for example an array or any other JSON type).\n<br>\nA malicious client can send large arrays and cause memory exhaustion. The WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-30
    gettext_noop("The option <code>xfer.file.auto_accept_nicks</code> is a list of nicks for which incoming files and chats are automatically accepted, with the format <code>server.nick</code> (for a specific server) or <code>nick</code> (for all servers).\n<br>\nFor the format <code>server.nick</code>, only the beginning of the server name is compared, so the nick is also auto-accepted on any other server whose name starts with the same chars.\n<br>\nFor example with <code>libera.alice</code>, files and chats sent by nick <code>alice</code> are automatically accepted on servers <code>libera</code>, <code>libera2</code> or <code>libera_test</code>.\n<br>\nOn these other servers, any user able to use this nick (which may not be registered there) can send files that are automatically saved in the download directory, or start DCC chats, without confirmation.")
    # Translators: WSA-2026-23
    gettext_noop("The output buffer used for charset conversion was allocated with 4 bytes per input byte, but some charsets like <code>TSCII</code> produce more (up to 12 bytes), and the replacement char \"?\" for invalid chars was written without checking the remaining size, so the output buffer could overflow.\n<br>\nFor example a malicious IRC server, or any user sending a message on a channel, could trigger the overflow when the decode charset is set to <code>TSCII</code>.\n<br>\nNote: the default decode charset <code>iso-8859-1</code> is not affected.")
    # Translators: WSA-2026-22
    gettext_noop("The path of hdata returned to the client with the \"weechat\" protocol is built in a buffer allocated with twice the length of the path received, but a variable name can be replaced by a hdata name more than twice longer (for example \"next_nick\" replaced by \"irc_channel_speaking\"), so that an authenticated client can write out of bounds with a path containing many such variables.")
    # Translators: WSA-2026-31
    gettext_noop("The relay plugin can require a Time-based One-Time Password (TOTP) as secondary authentication factor, when the option <code>relay.network.totp_secret</code> is set: the client sends the TOTP in the command <code>init</code> of the <code>weechat</code> protocol, or in the header <code>x-weechat-totp</code> of the <code>api</code> protocol.\n<br>\nThe TOTP received is validated with the info <code>totp_validate</code>, which uses the length of the TOTP received as number of digits, instead of the 6 digits generated by authenticator applications. As a shorter TOTP is the end of the full TOTP, the last 4 or 5 digits of the current TOTP are accepted: a client sending 4 digits has to guess one value out of 10,000 instead of 1,000,000.\n<br>\nIn addition, with the <code>weechat</code> protocol, the TOTP is added without any check to the arguments of the info <code>totp_validate</code>, which are separated by commas. With escaped commas in the TOTP, a client can add its own arguments to the info, like the number of TOTP accepted before and after the current one. With a large number, almost any TOTP is accepted, and the validation computes millions of hashes, blocking WeeChat for up to tens of seconds for each command <code>init</code>.\n<br>\nA remote user knowing the relay password can bypass the TOTP, and get full access to WeeChat through the relay; any remote user able to connect to the relay port, without knowing the relay password, can freeze WeeChat when TOTP is enabled, by sending such commands repeatedly.\n<br>\nWith the fix, the TOTP received from a client must have exactly 6 digits, otherwise it is rejected, with both protocols.\n<br>\nIn version 5.0.0, the info <code>totp_validate</code> has a new optional argument with the number of digits (6 by default), and the TOTP must have exactly this number of digits, containing only digits: this also protects scripts using this info. With older versions, scripts using the info <code>totp_validate</code> must check that the TOTP has the expected number of digits, and contains only digits, before calling the info.")
    # Translators: WSA-2026-32
    gettext_noop("The relay plugin checks the password received from a client in the command <code>init</code> of the <code>weechat</code> protocol, as plain text (option <code>password</code>) or hashed (option <code>password_hash</code>), for example with PBKDF2, which the client can choose in the command <code>handshake</code> (allowed by default, see option <code>relay.network.password_hash_algo</code>), and which computes the hash with the number of iterations set in the option <code>relay.network.password_hash_iterations</code> (100000 by default).\n<br>\nEvery option <code>password</code> and <code>password_hash</code> received in the command <code>init</code> is checked, so a single command <code>init</code> can contain thousands of hashed passwords, and force WeeChat to compute as many PBKDF2 hashes in the main loop, before the client is authenticated. As each hash takes several milliseconds to compute, a single command blocks WeeChat for minutes.\n<br>\nIn version 2.8, the client chooses the number of iterations (since version 2.9, it is set by the option <code>relay.network.password_hash_iterations</code>), so a single hashed password can block WeeChat even longer.\n<br>\nAny remote user able to connect to the relay port, without knowing the relay password, can freeze WeeChat, by sending such commands repeatedly.\n<br>\nWith the fix, only the first password (option <code>password</code> or <code>password_hash</code>) and the first TOTP (option <code>totp</code>) are checked, the next ones are ignored.\n<br>\nA new section in the user's guide describes how to protect the relay against abuse.")
    # Translators: WSA-2026-27
    gettext_noop("The relay plugin does not limit the length of IRC messages received from a client connected with the <code>irc</code> protocol: each message is fully parsed, including all its parameters, before the client is authenticated.\n<br>\nA message of a few megabytes with millions of parameters blocks WeeChat for a long time while it is parsed, and the memory used during parsing is much greater than the size of the message (hundreds of megabytes).\n<br>\nAny remote user able to connect to the relay port, without knowing the relay password, can freeze WeeChat and cause high CPU and memory usage, by sending such messages repeatedly.\n<br>\nWith the fix, IRC messages longer than 4096 bytes are ignored and WeeChat replies with numeric 417 (<code>ERR_INPUTTOOLONG</code>), like IRC servers do.")
    # Translators: WSA-2026-19
    gettext_noop("The relay plugin fails to reject invalid websocket frames.\n<br>\nA malicious client sending invalid websocket frames can lead to memory exhaustion and the WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-34
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Cancel the pending offers from unknown users in the xfer buffer (<code>/xfer</code>), with the input <code>c</code> on the selected line</li>\n  <li>If DCC is not used, unload the xfer plugin: <code>/plugin unload xfer</code>, and do not load it on startup, see: <code>/help weechat.plugin.autoload</code></li>\n</ul>")
    # Translators: WSA-2026-35
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only to trusted remote relays, and disconnect from the others: <code>/remote disconnect &lt;name&gt;</code>, see: <code>/help remote</code></li>\n  <li>Use TLS to connect to the remote relays (URL starting with <code>https://</code>), see: <code>/help remote</code></li>\n</ul>")
    # Translators: WSA-2026-29
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only to trusted remote relays</li>\n  <li>Connect only with TLS (URL starting with <code>https://</code>) and certificate verification enabled (default), to prevent man-in-the-middle attacks, see: <code>/help remote</code> and option <code>relay.remote.xxx.tls_verify</code></li>\n</ul>")
    # Translators: WSA-2026-26
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only with TLS and certificate verification enabled (default), to prevent man-in-the-middle attacks, see: <code>/help irc.server_default.tls</code> and <code>/help irc.server_default.tls_verify</code></li>\n  <li>Use the SASL mechanism <code>external</code> with a client certificate, see: <code>/help irc.server_default.sasl_mechanism</code></li>\n  <li>Use a strong password, unique for each IRC server, to make an offline dictionary attack ineffective</li>\n</ul>")
    # Translators: WSA-2026-1
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Disable permessage-deflate compression: <code>relay.network.websocket_permessage_deflate</code> (recommended)</li>\n  <li>Remove all relays with protocol \"api\", see: <code>/help relay</code></li>\n  <li>Unload relay plugin with command: <code>/plugin unload relay</code> and see: <code>/help weechat.plugin.autoload</code></li>\n  <li>Secure relay to allow only trusted IP addresses, see: <code>/help relay.network.allowed_ips</code></li>\n</ul>")
    # Translators: WSA-2026-28
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Disable the automatic resume of file transfers: <code>/set xfer.file.auto_resume off</code></li>\n  <li>Keep the automatic accept of incoming files disabled (default) and accept files only from trusted users, see: <code>/help xfer.file.auto_accept_files</code></li>\n  <li>Check the size or the checksum of files received after a resumed transfer</li>\n</ul>")
    # Translators: WSA-2026-27
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Do not use the relay with the <code>irc</code> protocol, see: <code>/relay list</code> and <code>/help relay</code></li>\n  <li>Restrict the IP addresses allowed to connect to the relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Listen only on a local address or a UNIX domain socket, see: <code>/help relay.network.bind_address</code> and <code>/help relay</code></li>\n</ul>")
    # Translators: WSA-2026-32
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Do not use the relay with the <code>weechat</code> protocol, see: <code>/relay list</code> and <code>/help relay</code></li>\n  <li>Restrict the IP addresses allowed to connect to the relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Listen only on a local address or a UNIX domain socket, and connect through a VPN or an SSH tunnel, see: <code>/help relay.network.bind_address</code> and <code>/help relay</code></li>\n  <li>Do not allow PBKDF2 hash algorithms, see: <code>/help relay.network.password_hash_algo</code></li>\n</ul>")
    # Translators: WSA-2026-30
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Keep the option <code>xfer.file.auto_accept_nicks</code> empty (default), see: <code>/help xfer.file.auto_accept_nicks</code></li>\n  <li>Check that no server name in this option is the beginning of another server name, see: <code>/server list</code></li>\n</ul>")
    # Translators: WSA-2026-25
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Keep the server option <code>autojoin_dynamic</code> disabled (default) and check that the server option <code>autojoin</code> does not contain <code>${</code>, see: <code>/help irc.server_default.autojoin_dynamic</code></li>\n  <li>Do not connect to untrusted IRC URLs (<code>irc://...</code>) and do not use WeeChat as handler of <code>irc://</code> links</li>\n  <li>Do not use variables <code>$nick</code>, <code>$channel</code> and <code>$server</code> in commands <code>/allchan</code>, <code>/allpv</code> and <code>/allserv</code></li>\n</ul>")
    # Translators: WSA-2026-10
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Remove all relays with protocol \"api\" or \"weechat\", see: <code>/help relay</code></li>\n  <li>Unload relay plugin with command: <code>/plugin unload relay</code> and see: <code>/help weechat.plugin.autoload</code></li>\n  <li>Secure relay to allow only trusted IP addresses, see: <code>/help relay.network.allowed_ips</code></li>\n</ul>")
    # Translators: WSA-2026-9, WSA-2025-8
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Remove all relays with protocol \"api\", see: <code>/help relay</code></li>\n  <li>Unload relay plugin with command: <code>/plugin unload relay</code> and see: <code>/help weechat.plugin.autoload</code></li>\n  <li>Secure relay to allow only trusted IP addresses, see: <code>/help relay.network.allowed_ips</code></li>\n</ul>")
    # Translators: WSA-2026-22
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Remove all relays with protocol \"weechat\", see: <code>/help relay</code></li>\n  <li>Unload relay plugin with command: <code>/plugin unload relay</code> and see: <code>/help weechat.plugin.autoload</code></li>\n</ul>")
    # Translators: WSA-2026-4, WSA-2026-2, WSA-2021-1
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Remove all relays, see: <code>/help relay</code></li>\n  <li>Unload relay plugin with command: <code>/plugin unload relay</code> and see: <code>/help weechat.plugin.autoload</code></li>\n  <li>Secure relay to allow only trusted IP addresses, see: <code>/help relay.network.allowed_ips</code></li>\n</ul>")
    # Translators: WSA-2026-31
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Restrict the IP addresses allowed to connect to the relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Listen only on a local address or a UNIX domain socket, and connect through a VPN or an SSH tunnel, see: <code>/help relay.network.bind_address</code> and <code>/help relay</code></li>\n  <li>Do not use the relay with the <code>weechat</code> protocol, which is the most affected, see: <code>/relay list</code> and <code>/help relay</code></li>\n  <li>Use a strong password for the relay, unique and not shared with other services, see: <code>/help relay.network.password</code></li>\n</ul>")
    # Translators: WSA-2013-2
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Turn off option to send unknown commands: <code>/set irc.network.send_unknown_commands off</code></li>\n  <li>Do not use formatting chars like \"%\" when sending unknown commands to server.</li>\n</ul>")
    # Translators: WSA-2026-33
    gettext_noop("To mitigate this issue, disable the capability <code>message-tags</code> (this also disables the features using it, like the typing status), then reconnect to the servers:\n<ul>\n  <li><code>/set irc.server_default.capabilities \"*,!message-tags\"</code></li>\n  <li>Same for the option <code>irc.server.xxx.capabilities</code> of each server where it is set, see: <code>/help irc.server_default.capabilities</code></li>\n</ul>")
    # Translators: WSA-2012-1
    gettext_noop("Turn off handling of colors in incoming IRC messages: <code>/set irc.network.colors_receive off</code>.")
    # Translators: WSA-2026-6
    gettext_noop("Turn off option to include nick in filename: <code>/set xfer.file.use_nick_in_filename off</code>.")
    # Translators: WSA-2026-29
    gettext_noop("Uncontrolled Resource Consumption")
    # Translators: WSA-2026-24
    gettext_noop("Unload relay plugin with command: /plugin unload relay and see: <code>/help weechat.plugin.autoload</code>.")
    # Translators: WSA-2026-20, WSA-2026-19, WSA-2026-18
    gettext_noop("Unload relay plugin with command: <code>/plugin unload relay</code> and see: <code>/help weechat.plugin.autoload</code>.")
    # Translators: WSA-2026-17, WSA-2026-16, WSA-2026-15, WSA-2026-7
    gettext_noop("Unload xfer plugin with command: <code>/plugin unload xfer</code> and see: <code>/help weechat.plugin.autoload</code>.")
    # Translators: WSA-2012-2
    gettext_noop("Untrusted command for function hook_process could lead to execution of commands, because of shell expansions (so the problem is only caused by some scripts, not by WeeChat itself).")
    # Translators: WSA-2026-14, WSA-2026-13
    gettext_noop("Use After Free")
    # Translators: WSA-2017-2
    gettext_noop("Use of invalid pointer in build of log filename.")
    # Translators: WSA-2026-14
    gettext_noop("Use-after-free and double free when a remote relay sends an event with an array as body.")
    # Translators: WSA-2026-13
    gettext_noop("Use-after-free in the irc plugin when a batched message disconnects the server.")
    # Translators: WSA-2026-2
    gettext_noop("WeeChat uses non-constant time password/hash comparison in the Relay plugin and in TOTP validation.\n<br>\nThis could allow an attacker to guess a password, a hash or a TOTP and bypass relay authentication.")
    # Translators: WSA-2026-28
    gettext_noop("When a DCC file transfer is resumed (option <code>xfer.file.auto_resume</code>, enabled by default), WeeChat sends a DCC RESUME message with the size of the partial file already received, and the remote peer replies with a DCC ACCEPT message containing the position to resume from.\n<br>\nThe position received in DCC ACCEPT is not checked against the position sent by WeeChat, and it replaces it:\n<ul>\n  <li>With a position equal to the file size, the transfer is immediately marked as successfully completed: the truncated partial file is kept as if it was complete, and its temporary suffix (option <code>xfer.file.download_temporary_suffix</code>) is removed.</li>\n  <li>With any other position, the data received is appended to the partial file at the wrong offset, so the file received is corrupted.</li>\n</ul>\nThe transfer is identified only by its port, so a DCC ACCEPT message sent by another IRC user knowing the port can have the same effect.\n<br>\nIn addition, the position received in DCC RESUME and DCC ACCEPT is not parsed strictly: an invalid value is not rejected, and when sending a file, a position greater than or equal to the file size is accepted.")
    # Translators: WSA-2026-35
    gettext_noop("When a WeeChat color code with an invalid background color (number 17 to 99) is displayed, WeeChat reads and writes memory outside of its color tables, which can crash WeeChat.\n<br>\nWeeChat color codes are removed from IRC and DCC chat messages, but not from lines received from a remote relay (command <code>/remote</code>): a malicious or compromised remote, or an attacker on a connection without TLS, can crash the connected WeeChat clients.")
    # Translators: WSA-2026-13
    gettext_noop("When a batch message is received and one of the messages causes a disconnection from the server, the remaining messages are reading data that is already freed.")
    # Translators: WSA-2026-34
    gettext_noop("When an IRC user offers a file with a passive DCC (reverse DCC), the xfer plugin opens a socket for this transfer.\n<br>\nThe socket is opened and bound to a local port as soon as the offer is received, before the user accepts it.\n<br>\nPending offers have no timeout and no limit: the socket stays open until the transfer is accepted or removed.\n<br>\nAny IRC user can send many such offers, each one keeping a file descriptor open in WeeChat.\n<br>\nWhen the limit of open files is reached, WeeChat cannot open new files or sockets.\n<br>\nFor example, new log files cannot be opened, and new connections to IRC servers or from relay clients fail.\n<br>\nPending offers also reserve ports of the option <code>xfer.network.port_range</code>, so other DCC transfers can fail.\n<br>\nWith the fix, the socket is opened only when the transfer is accepted, manually or automatically.\n<br>\nIn addition, a resumed transfer fails if DCC ACCEPT is not received before the timeout (option <code>xfer.network.timeout</code>).")
    # Translators: WSA-2026-29
    gettext_noop("When connecting to a remote relay (command <code>/remote</code>), WeeChat sends a handshake request and the remote replies with the password hash algorithm and the number of hash iterations to use for authentication.\n<br>\nThe number of iterations is not checked: a malicious remote, or a man-in-the-middle when the connection is not secured with TLS, can send a huge number of iterations (up to about 2 billion), so that WeeChat is blocked for a very long time while computing the password hash with the algorithm <code>pbkdf2+sha256</code> or <code>pbkdf2+sha512</code>.\n<br>\nWith the fix, the number of iterations must be between 1 and 1000000 (the range allowed in option <code>relay.network.password_hash_iterations</code>), otherwise the handshake fails and WeeChat disconnects from the remote.")
    # Translators: WSA-2026-1
    gettext_noop("When decompressing a websocket frame received from a Relay client with \"api\" protocol and permessage-deflate enabled, WeeChat allocates memory without upper limit.\n<br>\nIn case of highly compressed frame, this can lead to memory exhaustion and the WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-8
    gettext_noop("When dumping Relay data with <code>/debug dump</code> or <code>/debug dump relay</code>, any HTTP request with path_items defined causes an out-of-bounds read.")
    # Translators: WSA-2026-20
    gettext_noop("When queuing data of sending to clients, the Relay plugin builds a partial buffer.\n<br>\nThere is no limit for the allocated buffer.\n<br>\nA malicious unauthenticated client sending PING control frames can can lead to memory exhaustion and the WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-6
    gettext_noop("When receiving a DCC file, the filename built contains the remote nick (the option <code>xfer.file.use_nick_in_filename</code> is on by default).\n<br>\nIf the nick contains special characters, the file could be written outside of the configured download path.\n<br>\nXfer never overwrites existing files, so if a file exists with the same name, a suffix like \".1\" is appended to the filename.")
    # Translators: WSA-2026-15
    gettext_noop("When receiving a DCC file, the filename may contain directory separator that is not the platform-native one (for example \"/\" received on Windows or \"\\\" received on Linux). This separator may be interpreted as a directory separator, so the file could be written outside of the configured download path.\n<br>\nXfer never overwrites existing files, so if a file exists with the same name, a suffix like \".1\" is appended to the filename.")
    # Translators: WSA-2026-18
    gettext_noop("When receiving a text message from a client, the Relay plugin builds a partial buffer until the end of text is found.\n<br>\nThere is no limit for the allocated buffer.\n<br>\nA malicious client sending large amount of data without end of text can lead to memory exhaustion and the WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-24
    gettext_noop("When receiving an HTTP request from a client, the Relay plugin keeps all the header lines received until the end of headers is found.\n<br>\nThere is no limit for the allocated buffer, and this happens before the client is authenticated.\n<br>\nA malicious unauthenticated client sending an unlimited number of header lines can lead to memory exhaustion and the WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-3
    gettext_noop("When receiving data on the socket, the IRC plugin builds a partial message until \"\\r\\n\" is found.\n<br>\nThere is no limit for the allocated message.\n<br>\nA malicious server sending large amount of data without end of message (\"\\r\\n\") can lead to memory exhaustion and the WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-16
    gettext_noop("When receiving part of Xfer chat message, the Xfer plugin builds a partial buffer until the end of message is found.\n<br>\nThere is no limit for the allocated buffer.\n<br>\nA malicious client sending large amount of data without end of message can lead to memory exhaustion and the WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-4
    gettext_noop("When receiving part of websocket frame, HTTP message or HTTP body, the Relay plugin builds a partial buffer until the end of data is found.\n<br>\nThere is no limit for the allocated buffer.\n<br>\nA malicious client sending large amount of data without end of websocket frame or HTTP message/body can lead to memory exhaustion and the WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-17
    gettext_noop("When resuming a DCC file transfer, a peer can start it without user manual acceptance.")
    # Translators: WSA-2026-21
    gettext_noop("When the IRC server sends an empty PREFIX in message 005 and the connection is lost before message 001, the nicks are kept with 1-byte prefixes while the default prefix chars (\"@+\") are restored on reconnection, so that the next prefix set on a nick (for example with message 353) is written out of bounds.\n<br>\nNote: a \"normal\" IRC server should not send an empty PREFIX in message 005, so the problem should be limited to malicious IRC servers.")
    # Translators: WSA-2026-11
    gettext_noop("When writing a log file, a specific char used internally as separator may be used to forge a new path that can be outside the path configured by the option <code>logger.file.path</code>.")
    # Translators: WSA-2026-26
    gettext_noop("With SASL mechanisms <code>scram-sha-1</code>, <code>scram-sha-256</code> and <code>scram-sha-512</code>, the IRC plugin does not properly check the data received from the server:\n<ul>\n  <li>The SASL success (numeric 903 or 907) is accepted even if the server did not send its signature, so the server is not authenticated: a malicious server, or a man-in-the-middle, can impersonate the IRC server without knowing the password.</li>\n  <li>The iteration count is not checked: a malicious server, or a man-in-the-middle, can send a very low iteration count (for example 1), so that the client proof sent by WeeChat makes an offline dictionary attack on the password cheap, or a very high iteration count, so that WeeChat is blocked for a long time while computing the proof.</li>\n  <li>The server nonce is not checked: it must start with the nonce sent by the client, as required by RFC 5802.</li>\n</ul>\nThe purpose of SCRAM is to authenticate both the client and the server without sending the password to the server, so these missing checks defeat the protection expected by users choosing these mechanisms.")
    # Translators: WSA-2020-2
    gettext_noop("With WeeChat ≥ 1.1, you can create a trigger:\n\n<p><pre><code>/trigger add fix_irc_352 modifier \"irc_in_352\" \"${arguments} =~ .* \\*$\" \"/.*//\"</code></pre></p>\n\nWith any older version, there is no simple mitigation, you must upgrade WeeChat.")
    # Translators: WSA-2017-1
    gettext_noop("With WeeChat ≥ 1.1, you can create a trigger:\n\n<p><pre><code>/trigger add irc_dcc_quotes modifier \"irc_in_privmsg\" \"${arguments} =~ ^[^ ]+ :${\\x01}DCC SEND ${\\x22} \" \"/.*//\"</code></pre></p>\n\nWith any older version, there is no simple mitigation, you must upgrade WeeChat.")
    # Translators: WSA-2026-15, WSA-2026-6
    gettext_noop("Write of DCC file received outside of configured download path.")
    # Translators: WSA-2026-11
    gettext_noop("Write of logger file outside of configured path.")
    # Translators: WSA-2026-34, WSA-2026-30, WSA-2026-28, WSA-2026-17, WSA-2026-16, WSA-2026-15, WSA-2026-7, WSA-2026-6
    gettext_noop("Xfer")
    # Translators: WSA-2013-3
    gettext_noop("You can remove all relays of type \"irc\", see <code>/help relay</code>.")
    # Translators: WSA-2017-2
    gettext_noop("You can unload the logger plugin, thus stopping recording of all buffers: <code>/plugin unload logger</code>.")
