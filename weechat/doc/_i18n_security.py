# This file is auto-generated after changes in database, DO NOT EDIT!

"""Translations for doc/security."""

from django.utils.translation import gettext_noop


def __i18n_doc_security():
    """Translations for doc/security."""
    # Translators: WSA-2026-41
    gettext_noop("A WeeChat hashtable with string values can contain NULL values, and the conversion of such a hashtable to a PHP array did not check the values, which caused a NULL pointer dereference.\n<br>\nFor example the info <code>irc_message_parse</code> returns a hashtable with a NULL value for each IRC tag without value (like <code>@+typing</code> or <code>@bot</code>): an IRC message with such a tag sent by the server or by another user (client tags are relayed by servers supporting the capability <code>message-tags</code>) makes WeeChat crash if a PHP script parses this message with <code>weechat_info_get_hashtable(\"irc_message_parse\", ...)</code>, for example in a modifier or a signal callback.\n<br>\nWeeChat crashes immediately, without saving the configuration.\n<br>\nOnly users with a PHP script using such hashtables are affected.\n<br>\nWith the fix, a NULL value is converted to PHP <code>null</code>; the conversion of a PHP array to a hashtable is also fixed to accept a <code>null</code> value and ignore items with an integer key or a value which is not a string.")
    # Translators: WSA-2025-6
    gettext_noop("A buffer overflow happens in base 32 encoding in evaluated expressions, where padding is made in the resulting string.")
    # Translators: WSA-2020-3
    gettext_noop("A buffer overflow happens when a new IRC message 005 is received with longer nick prefixes.\n<br>\nNote: a \"normal\" IRC server should not send again a message 005 with new nick prefixes, so the problem should be limited to malicious IRC servers.")
    # Translators: WSA-2012-1
    gettext_noop("A buffer overflow happens when decoding some IRC colors in strings.")
    # Translators: WSA-2004-1
    gettext_noop("A buffer overflows happens in build of strings in different places.")
    # Translators: WSA-2026-60
    gettext_noop("A buffer with free content cannot be merged with other buffers, but the type of a merged buffer could be changed to free content (buffer property \"type\"): the buffer kept the lines of the merged buffers, which are formatted lines without position in a buffer with free content.\n<br>\nWhen the buffer was displayed, the position of these lines was used as an index in the array of window coordinates, which was written before its beginning, on each display of the buffer. This corrupts the memory and WeeChat could crash.\n<br>\nSince version 4.3.0, the type of a buffer can be changed by a remote relay (command <code>/remote</code>): if a remote buffer is merged with another buffer, a malicious remote relay could change its type to free content and trigger the issue.\n<br>\nThe same issue happens locally with the command <code>/buffer set type free</code> on a merged buffer, or with scripts setting the type of a merged buffer.\n<br>\nWith the fix, the buffer is unmerged before its type is changed to free content, and lines with no position are not displayed in a buffer with free content.")
    # Translators: WSA-2026-63
    gettext_noop("A client of an \"irc\" relay can send messages to another IRC server than the one of the relay.")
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
    # Translators: WSA-2026-63
    gettext_noop("A relay with \"irc\" protocol can be bound to a single IRC server (for example <code>/relay add irc.libera 8000</code>): the clients connected to this relay must be able to send messages only to this server.\n<br>\nMessages received from the client are converted to IRC commands executed in WeeChat, like <code>/join</code>, <code>/notice</code>, <code>/query</code> and <code>/quote</code>. The start of the arguments was not checked, so it could be an option of the command.\n<br>\nWith the option <code>-server</code> (for example as target of a PRIVMSG message), a client could join channels and send any IRC message on another server to which WeeChat is connected, with the nick of the user on this server. The messages received from the other server are not sent to the client.\n<br>\nThe client must be authenticated with the relay password, unless empty passwords are allowed (option <code>relay.network.allow_empty_password</code>, off by default). Relays with \"irc\" protocol not bound to a server are not concerned, since the client can already choose any server.\n<br>\nWith the fix, messages JOIN, NOTICE, PRIVMSG and unknown commands starting with an option are refused.")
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
    # Translators: WSA-2026-49, WSA-2026-34, WSA-2026-32, WSA-2026-27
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
    # Translators: WSA-2026-45
    gettext_noop("Certificate fingerprint of IRC server not enforced when TLS verification is disabled.")
    # Translators: WSA-2026-61, WSA-2026-60, WSA-2026-58, WSA-2026-59, WSA-2026-57, WSA-2026-55, WSA-2026-54, WSA-2026-23, WSA-2025-7, WSA-2025-6, WSA-2025-5, WSA-2025-4, WSA-2025-3, WSA-2025-2, WSA-2025-1
    gettext_noop("Core")
    # Translators: WSA-2004-1
    gettext_noop("Core, IRC")
    # Translators: WSA-2024-1
    gettext_noop("Core, Plugins")
    # Translators: WSA-2026-38
    gettext_noop("Crash and memory disclosure with a server mask in command PASS received from a relay client.")
    # Translators: WSA-2026-39
    gettext_noop("Crash and memory disclosure with an invalid pointer in command hdata received from a relay client.")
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
    # Translators: WSA-2026-41
    gettext_noop("Crash when a hashtable with a NULL value is converted to an array in a PHP script.")
    # Translators: WSA-2012-1
    gettext_noop("Crash when decoding IRC colors.")
    # Translators: WSA-2009-1
    gettext_noop("Crash when receiving WeeChat color codes in IRC messages.")
    # Translators: WSA-2020-2
    gettext_noop("Crash when receiving a malformed IRC message 352 (WHO).")
    # Translators: WSA-2026-40
    gettext_noop("Crash with a string that can not be converted in a callback of a Guile script.")
    # Translators: WSA-2017-2
    gettext_noop("Date/time conversion specifiers are expanded after replacing buffer local variables in name of log files. In some cases, this can lead to an error in function strftime and a crash caused by the use of an uninitialized buffer.")
    # Translators: WSA-2026-53
    gettext_noop("Deletion of user scripts and files with a script name containing a comma, a space or a control char, or starting with \"-\" in the scripts repository file.")
    # Translators: WSA-2026-37
    gettext_noop("Denial of service with a big websocket frame received in many small parts from a relay client or a remote relay.")
    # Translators: WSA-2026-27
    gettext_noop("Denial of service with huge IRC messages received from a relay client.")
    # Translators: WSA-2026-32
    gettext_noop("Denial of service with many passwords in command init received from a relay client.")
    # Translators: WSA-2026-36
    gettext_noop("Denial of service with partial messages received in many small parts from a relay client.")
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
    # Translators: WSA-2026-55
    gettext_noop("Evaluation of the value of variables in conditions with a sub-expression between parentheses followed by text.")
    # Translators: WSA-2026-25
    gettext_noop("Evaluation of untrusted strings received from the IRC server or an IRC URL.")
    # Translators: WSA-2026-62
    gettext_noop("Execution of WeeChat commands by a client of an \"irc\" relay with a crafted channel name in a PRIVMSG message.")
    # Translators: WSA-2026-66
    gettext_noop("Execution of code by a client of a \"weechat\" relay with an info, bypassing the restriction on commands.")
    # Translators: WSA-2026-64
    gettext_noop("Execution of code by a malicious remote relay when a completion is made in a remote buffer.")
    # Translators: WSA-2026-67
    gettext_noop("Execution of system commands by a relay client with text sent to an exec buffer, bypassing the restriction on commands.")
    # Translators: WSA-2026-49
    gettext_noop("Freeze and memory exhaustion when a line with a big line number is received from a remote relay in a buffer with free content.")
    # Translators: WSA-2026-40
    gettext_noop("Guile")
    # Translators: WSA-2026-23
    gettext_noop("Heap buffer overflow in charset conversion.")
    # Translators: WSA-2026-21
    gettext_noop("Heap buffer overflow in nick prefixes after a reconnection.")
    # Translators: WSA-2026-22
    gettext_noop("Heap buffer overflow in path of hdata sent to clients with \"weechat\" protocol.")
    # Translators: WSA-2026-23, WSA-2026-22
    gettext_noop("Heap-based Buffer Overflow")
    # Translators: WSA-2026-54
    gettext_noop("High CPU usage and freeze of WeeChat with many strings having the same hash in hashtables, like IRC message tags or HTTP parameters received by the relay.")
    # Translators: WSA-2026-46
    gettext_noop("High CPU usage when a relay client sends many requests in a single message (\"api\" protocol).")
    # Translators: WSA-2026-52
    gettext_noop("High CPU usage when headers \"Accept-Encoding\" or \"Sec-WebSocket-Extensions\" are repeated in an HTTP request received by a relay, before authentication.")
    # Translators: WSA-2026-44
    gettext_noop("High CPU usage when many IRC batches are pending.")
    # Translators: WSA-2026-43
    gettext_noop("High CPU usage when the IRC server restarts a SCRAM SASL authentication many times.")
    # Translators: WSA-2026-45, WSA-2026-44, WSA-2026-43, WSA-2026-33, WSA-2026-26, WSA-2026-25, WSA-2026-21, WSA-2026-13, WSA-2026-12, WSA-2026-5, WSA-2026-3, WSA-2020-3, WSA-2020-2, WSA-2020-1, WSA-2017-1, WSA-2013-2, WSA-2013-1, WSA-2012-1, WSA-2011-1, WSA-2009-1
    gettext_noop("IRC")
    # Translators: WSA-2022-1
    gettext_noop("IRC, Plugins")
    # Translators: WSA-2026-31, WSA-2026-26
    gettext_noop("Improper Authentication")
    # Translators: WSA-2026-45
    gettext_noop("Improper Certificate Validation")
    # Translators: WSA-2026-64
    gettext_noop("Improper Control of Generation of Code ('Code Injection')")
    # Translators: WSA-2026-1
    gettext_noop("Improper Handling of Highly Compressed Data (Data Amplification)")
    # Translators: WSA-2026-33, WSA-2026-28
    gettext_noop("Improper Input Validation")
    # Translators: WSA-2026-15, WSA-2026-11, WSA-2026-6
    gettext_noop("Improper Limitation of a Pathname to a Restricted Directory (\"Path Traversal\")")
    # Translators: WSA-2026-56
    gettext_noop("Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')")
    # Translators: WSA-2026-63, WSA-2026-53
    gettext_noop("Improper Neutralization of Argument Delimiters in a Command ('Argument Injection')")
    # Translators: WSA-2026-57
    gettext_noop("Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')")
    # Translators: WSA-2026-62
    gettext_noop("Improper Neutralization of Special Elements used in a Command ('Command Injection')")
    # Translators: WSA-2026-25
    gettext_noop("Improper Neutralization of Special Elements used in an Expression Language Statement")
    # Translators: WSA-2026-55
    gettext_noop("Improper Neutralization of Special Elements used in an Expression Language Statement ('Expression Language Injection')")
    # Translators: WSA-2026-38
    gettext_noop("Improper Neutralization of Wildcards or Matching Symbols")
    # Translators: WSA-2026-48
    gettext_noop("Improper Restriction of Excessive Authentication Attempts")
    # Translators: WSA-2026-35
    gettext_noop("Improper Validation of Array Index")
    # Translators: WSA-2022-1, WSA-2011-1
    gettext_noop("Improper certificate validation")
    # Translators: WSA-2012-2
    gettext_noop("Improper input validation")
    # Translators: WSA-2026-59
    gettext_noop("In the bar item \"buffer_nicklist\", when the color of a nick, the color of a nick prefix or the color of a group contains a dot, it is the name of an option: the value of this option was read as a color, without checking the type of the option and if it has a value.\n<br>\nWith an option that is not a color (for example an integer or a string), its value was used as a color number, which was read out of bounds of the array of WeeChat colors, and the string read at this address was displayed; with a color option without value, a NULL pointer was dereferenced. In both cases, WeeChat could crash when displaying the nicklist.\n<br>\nSince version 4.3.0, the colors of nicks and groups are received unchanged from a remote relay (command <code>/remote</code>): a malicious remote relay could crash WeeChat as soon as a remote buffer is displayed with the nicklist bar (in the default layout), for example with the color name <code>weechat.history.max_buffer_lines_number</code>.\n<br>\nThe same issue happens with the local configuration (for example with an option name in <code>irc.color.nick_prefixes</code>) or with scripts setting the colors of nicks.\n<br>\nWith the fix, the option is used only if it is a color option with a value, otherwise no color is used.")
    # Translators: WSA-2026-55
    gettext_noop("In the evaluation of conditions (triggers, bars, <code>${if:...}</code>, <code>/eval -c</code>, function <code>string_eval_expression</code> of the plugin API), when an operand starts with a sub-expression between parentheses followed by text, like <code>(${tg_message}) x</code> in the condition <code>(${tg_message}) x =- foo</code>, the value of the sub-expression was put back in the expression and evaluated a second time.\n<br>\nSo a string like <code>${...}</code> in the value of a variable was replaced by the evaluated expression: with a trigger condition of this shape using a message received from IRC, any user able to send a message to WeeChat (private message or channel) could make WeeChat evaluate any expression, for example:\n<ul>\n  <li>test the value of a secured data (<code>${sec.data.xxx}</code>), an option or an environment variable, one character at a time, depending on whether the trigger runs its command or not</li>\n  <li>use a lot of memory and CPU (<code>${repeat:...}</code>), or crash WeeChat with an invalid pointer (<code>${hdata[0x...]...}</code>)</li>\n</ul>\nThis happens only with a condition of this shape written by the user: the default triggers and bars are not affected, and conditions where a sub-expression between parentheses is a whole operand (like <code>${tg_displayed} &amp;&amp; (${tg_highlight} || ${tg_msg_pv})</code>) are not affected.\n<br>\nWith the fix, the sub-expression is evaluated once, and only the variables in the text after the closing parenthesis are replaced.")
    # Translators: WSA-2026-65
    gettext_noop("Inclusion of Functionality from Untrusted Control Sphere")
    # Translators: WSA-2026-30
    gettext_noop("Incoming files and chats auto-accepted from a nick on the wrong server.")
    # Translators: WSA-2026-67, WSA-2026-66, WSA-2026-17
    gettext_noop("Incorrect Authorization")
    # Translators: WSA-2026-30
    gettext_noop("Incorrect Comparison")
    # Translators: WSA-2026-54, WSA-2026-52, WSA-2026-46, WSA-2026-44, WSA-2026-37, WSA-2026-36
    gettext_noop("Inefficient Algorithmic Complexity")
    # Translators: WSA-2026-57
    gettext_noop("Injection of options in configuration files with lines longer than 16 KB.")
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
    # Translators: WSA-2026-65
    gettext_noop("Local execution of commands bound to keys by a malicious remote relay.")
    # Translators: WSA-2026-56, WSA-2026-11, WSA-2017-2
    gettext_noop("Logger")
    # Translators: WSA-2026-48
    gettext_noop("Many passwords can be tried in a single connection with command PASS received from a relay client (\"irc\" protocol).")
    # Translators: WSA-2026-24, WSA-2026-20, WSA-2026-19, WSA-2026-18, WSA-2026-16, WSA-2026-4, WSA-2026-3
    gettext_noop("Memory Allocation with Excessive Size Value")
    # Translators: WSA-2026-50
    gettext_noop("Memory leak for each HTTP request with parameters received by a relay with \"api\" protocol, before authentication.")
    # Translators: WSA-2026-51
    gettext_noop("Memory leak for each websocket connection to a relay with header \"Sec-WebSocket-Protocol\", before authentication with \"weechat\" and \"irc\" protocols.")
    # Translators: WSA-2026-9
    gettext_noop("Memory leak in API relay, endpoint \"handshake\".")
    # Translators: WSA-2026-50, WSA-2026-51, WSA-2026-9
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
    # Translators: WSA-2026-41, WSA-2025-8
    gettext_noop("NULL Pointer Dereference")
    # Translators: WSA-2026-2
    gettext_noop("Non-constant time password/hash comparison.")
    # Translators: WSA-2026-2
    gettext_noop("Observable Timing Discrepancy")
    # Translators: WSA-2026-38
    gettext_noop("On a relay with the <code>irc</code> protocol not bound to a server (for example <code>/relay add irc 8000</code>), the client chooses the IRC server in the command <code>PASS server:password</code>.\n<br>\nThe server name was checked with a function accepting a mask, so a mask like <code>*</code> was accepted as long as it matched a connected server, then used to build the masks of signals hooked for the client in a buffer of 128 bytes. With a long mask, only the wildcards were kept, and the client received all WeeChat signals, whose data is not always a string.\n<br>\nAn authenticated client (knowing the relay password, or any client if the option <code>relay.network.allow_empty_password</code> is enabled) can crash WeeChat (NULL pointer dereference or use after free), and receive raw memory contents of WeeChat (including memory addresses). With a short mask like <code>*</code>, the client also receives the IRC messages of other servers.\n<br>\nRelays bound to a server (for example <code>/relay add irc.libera 8000</code>) are not affected.\n<br>\nWith the fix, the server name must be exactly the name of an existing server, otherwise an error is sent to the client and the client is disconnected.")
    # Translators: WSA-2026-39
    gettext_noop("On a relay with the <code>weechat</code> protocol, the client can send the command <code>hdata</code> with a path starting with a pointer, for example <code>hdata buffer:0x1234abcd number,full_name</code>.\n<br>\nThe pointer was checked only in the lists of the hdata with flag \"check_pointers\", and any pointer was considered valid when the hdata has no such list (for example <code>line_data</code>, <code>nick</code>, <code>irc_channel</code> or <code>key</code>), so WeeChat read data at any address received from the client.\n<br>\nAn authenticated client (knowing the relay password, or any client if the option <code>relay.network.allow_empty_password</code> is enabled) can crash WeeChat with an invalid address, or read the memory of WeeChat at a chosen address, which can contain secrets (passwords, secured data, IRC credentials).\n<br>\nWith the default value of option <code>relay.network.commands</code> (<code>*,!quit</code>), an authenticated client can already execute WeeChat commands; the memory disclosure matters mostly when this option restricts the commands allowed, which does not prevent this issue.\n<br>\nWith the fix, a pointer received from the client must be found in one of the lists of the hdata, otherwise an empty hdata is returned; a pointer to a hdata without list is always refused. Paths starting with a list or a buffer, used by the known relay clients, are not affected.")
    # Translators: WSA-2026-47
    gettext_noop("Operation on a Resource after Expiration or Release")
    # Translators: WSA-2026-58, WSA-2026-59
    gettext_noop("Out-of-bounds Read")
    # Translators: WSA-2026-60
    gettext_noop("Out-of-bounds Write")
    # Translators: WSA-2026-8, WSA-2026-7, WSA-2026-5, WSA-2025-7, WSA-2025-5, WSA-2021-1, WSA-2020-2, WSA-2009-1
    gettext_noop("Out-of-bounds read")
    # Translators: WSA-2026-59
    gettext_noop("Out-of-bounds read in bar item \"buffer_nicklist\" when the color of a nick or group is an option that is not a color.")
    # Translators: WSA-2026-58
    gettext_noop("Out-of-bounds read in bars when bar item content contains bar item markers.")
    # Translators: WSA-2026-21, WSA-2025-6, WSA-2025-4, WSA-2020-3, WSA-2020-1, WSA-2017-1, WSA-2012-1, WSA-2004-1
    gettext_noop("Out-of-bounds write")
    # Translators: WSA-2026-60
    gettext_noop("Out-of-bounds write when a merged buffer is changed to a buffer with free content.")
    # Translators: WSA-2026-41
    gettext_noop("PHP")
    # Translators: WSA-2026-56
    gettext_noop("Path traversal in log file name with buffer local variables.")
    # Translators: WSA-2011-1
    gettext_noop("Possible man-in-the-middle attack in TLS connection to IRC server.")
    # Translators: WSA-2022-1
    gettext_noop("Possible man-in-the-middle attack in TLS connection to servers.")
    # Translators: WSA-2026-67, WSA-2026-66, WSA-2026-65, WSA-2026-64, WSA-2026-63, WSA-2026-62, WSA-2026-50, WSA-2026-49, WSA-2026-51, WSA-2026-52, WSA-2026-48, WSA-2026-47, WSA-2026-46, WSA-2026-39, WSA-2026-38, WSA-2026-37, WSA-2026-36, WSA-2026-35, WSA-2026-32, WSA-2026-31, WSA-2026-29, WSA-2026-27, WSA-2026-24, WSA-2026-22, WSA-2026-20, WSA-2026-19, WSA-2026-18, WSA-2026-14, WSA-2026-10, WSA-2026-9, WSA-2026-8, WSA-2026-4, WSA-2026-1, WSA-2025-8, WSA-2021-1, WSA-2013-3
    gettext_noop("Relay")
    # Translators: WSA-2026-47
    gettext_noop("Relay clients that can not be disconnected when several messages are received at once after a disconnection.")
    # Translators: WSA-2012-2
    gettext_noop("Remote execution of commands via scripts.")
    # Translators: WSA-2012-2
    gettext_noop("Remove/unload all scripts calling the API function hook_process.")
    # Translators: WSA-2006-1
    gettext_noop("Remove/unload all scripts calling the API function infobar_printf.")
    # Translators: WSA-2026-53
    gettext_noop("Script")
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
    # Translators: WSA-2026-40
    gettext_noop("The arguments and return value of the callbacks of Guile scripts were converted outside the catch of the Guile function call, so an error in the conversion of a string was not caught and Guile exited the process.\n<br>\nWeeChat accepts UTF-8 chars up to U+1FFFFF, while Guile accepts chars up to U+10FFFF only: a string containing a char above U+10FFFF (for example the bytes <code>F4 90 80 80</code>) received in an IRC message (channel or private message) can make WeeChat exit when it reaches a callback of a Guile script, for example a modifier like <code>irc_in2_privmsg</code> or <code>weechat_print</code> returning the received string.\n<br>\nIf a script sets the port conversion strategy to <code>'error</code>, any callback receiving a string is affected, and also strings with invalid UTF-8.\n<br>\nWeeChat exits immediately, without saving the configuration.\n<br>\nOnly users with a Guile script loaded are affected.\n<br>\nWith the fix, the conversion of arguments and return value is done inside the catch: the error is displayed and the callback returns no value (for example a modifier keeps the string unchanged).")
    # Translators: WSA-2026-57
    gettext_noop("The configuration files were read line by line with a fixed buffer of 16384 bytes, without checking if the whole line was read: a line longer than 16382 bytes was cut, and its end was parsed as a new line of the configuration file.\n<br>\nThere is no limit on the length of the values written in configuration files, so a long value was silently truncated on the next read, and its end could set any option of the file, create a section or set options to null; the lines after an injected section header were then read in this section, and these options were lost on the next save.\n<br>\nSince version 3.5, when the option <code>irc.server.xxx.autojoin_dynamic</code> is enabled (it is disabled by default), the channels joined and left are saved in the option <code>irc.server.xxx.autojoin</code>; when the IRC server forwards a channel of this option to another one (numeric 470), the channel is renamed in the option with the name chosen by the server, which can be very long.\n<br>\nA malicious IRC server, or a man-in-the-middle on a connection without TLS, could then make WeeChat save a line longer than 16 KB in file <code>irc.conf</code>, with any option at the cut position, for example <code>irc.server.xxx.command</code> with a command executed on each connection to the server (like <code>/exec</code>); the options were injected on the next read of the file (restart of WeeChat or command <code>/reload</code>).\n<br>\nLong values set by the user or by scripts were affected as well (values truncated and lines injected).\n<br>\nWith the fix, the whole line is read, whatever its length.")
    # Translators: WSA-2026-58
    gettext_noop("The content of a bar with horizontal filling is built by concatenating the values of its items, separated by internal markers (\"start item\" and \"start line item\"), without removing these markers from the item values.\n<br>\nWhen an item value contained these markers (for example the buffer title, the input prompt or the input line), the index of the current item was incremented past the number of items when the bar was drawn: an integer was read out of bounds of an array on each display of the bar, and invalid item indexes were stored in the coordinates of the bar.\n<br>\nOn a mouse event or in cursor mode on this bar, these invalid indexes were used to read the name and the buffer of the bar item, which could read a pointer out of bounds and crash WeeChat.\n<br>\nThese markers can be received from a remote relay (WeeChat ≥ 4.3.0, command <code>/remote</code>), in the buffer title, the modes or the input, or from scripts displaying text received from the network in a bar item or a buffer title; IRC is not affected because WeeChat color codes are removed from messages received from IRC servers.\n<br>\nWith the fix, the item index is kept in the range of bar items when the bar is drawn, the indexes are checked on focus, and these markers are removed from the values of bar items.")
    # Translators: WSA-2026-54
    gettext_noop("The keys of hashtables with string keys, and the strings shared in memory by WeeChat (like the tags of lines displayed in buffers), were hashed with a variant of the djb2 hash function, with no random seed and a poor mixing of bits: many different strings have exactly the same hash, the same in every WeeChat, so they are all stored in the same bucket of the hashtable whatever its size.\n<br>\nWith n such strings, each search or add of a string has to compare it with the n strings of the bucket, and each resize of the hashtable has a cost in n²: as WeeChat is single-threaded, it is frozen during this time.\n<br>\nWith the IRC capability <code>message-tags</code> (enabled by default), each tag of a message received is stored in the tags of the line displayed (<em>WeeChat ≥ 3.5.0</em>): any user able to send messages to WeeChat (private message or channel), on a server forwarding client-only tags (starting with <code>+</code>), or the IRC server itself, can send hundreds of messages with such tags; the strings remain in memory as long as the lines are kept in buffers, and with about 130,000 strings WeeChat can be frozen for several minutes.\n<br>\nWith a relay of type <code>api</code> (<em>WeeChat ≥ 4.3.0</em>), the parameters and headers of HTTP requests are stored in hashtables before authentication: a client able to connect to the relay port can make each request about 20 times slower to handle.\n<br>\nThere is no memory corruption and no leak of data, the impact is only a high CPU usage.\n<br>\nWith the fix, string keys are hashed with SipHash-2-4, using a 128-bit key generated randomly when WeeChat starts: without this key, it is not possible to compute strings having the same hash.")
    # Translators: WSA-2026-9
    gettext_noop("The messages received on \"handshake\" endpoint, which does not require authentication, are not freed if the content is not a JSON object (for example an array or any other JSON type).\n<br>\nA malicious client can send large arrays and cause memory exhaustion. The WeeChat process can be killed by the OOM killer.")
    # Translators: WSA-2026-56
    gettext_noop("The name of a log file is built with the mask (option <code>logger.file.mask</code> or options <code>logger.mask.*</code>), in which buffer local variables like <code>$server</code>, <code>$channel</code> or <code>$name</code> are replaced by their values; some of these values are received from the IRC server (channel names, nicks in private buffers).\n<br>\nThe directory separators in these values are replaced by the replacement char (option <code>logger.file.replacement_char</code>), but a value could still change the directory of the log file in these cases:\n<ul>\n  <li>a directory level of the mask which is only a local variable, like <code>$channel</code> in the mask <code>irc/$server/$channel/%Y-%m.weechatlog</code>, became <code>..</code> or <code>.</code> when the value was <code>..</code> or <code>.</code>, so the log file was written in the parent directory</li>\n  <li>since version 3.8, the conversion of the file name to lower case (option <code>logger.file.name_lower_case</code>, enabled by default) was done on the whole path, after the replacement of directory separators; this conversion turns some invalid UTF-8 sequences (overlong encodings) into <code>.</code> or <code>/</code>, so a value could add directory levels like <code>../../</code>, with the default mask too</li>\n  <li>when the replacement char contained a directory separator, it was used anyway, so a value could add a directory level</li>\n</ul>\nA malicious IRC server, or a user with a crafted nick or channel name when the server allows it, could then make WeeChat create directories and write log files (with an extension like <code>.weechatlog</code> coming from the mask) outside of the logs directory, anywhere the user can write.\n<br>\nThe invalid UTF-8 sequences are received as-is only when the charset plugin is not loaded or when the server has enabled the capability <code>UTF8ONLY</code>; otherwise they are converted by the charset plugin and are harmless.\n<br>\nWith the fix, each directory level of the mask is converted to lower case before the checks, the directory separators in values of local variables are replaced by <code>_</code> if the replacement char contains a directory separator, and a level which becomes <code>.</code>, <code>..</code> or empty after the expansion of local variables is replaced.")
    # Translators: WSA-2026-53
    gettext_noop("The names of scripts in the scripts repository file (option <code>script.scripts.url</code>) were checked only for path separators, but they are also used in lists of scripts separated by commas sent to the scripting plugins, in actions separated by spaces, and in command line options.\n<br>\nA repository entry with a name like <code>go.lua,x</code> made WeeChat unload and delete the script <code>go.lua</code> of the user (and its autoload link) when this entry was installed, followed by a use of freed memory; with a name like <code>important.txt,x</code>, a file in the WeeChat data directory was deleted. A name starting with \"-\" was read as an option, so that changing the autoload of this script changed the autoload of another script of the user.\n<br>\nThis can be triggered only by the server of the scripts repository (or by an attacker able to change the data on the network, if the URL of the repository does not use HTTPS), if the download of scripts is enabled (option <code>script.scripts.download_enabled</code>, off by default), and when the user installs, removes or changes the autoload of such a script.\n<br>\nWith the fix, script names containing a comma, a space or a control char, or starting with \"-\" are ignored when the repository file is read.")
    # Translators: WSA-2026-66
    gettext_noop("The option <code>relay.network.commands</code> (<code>relay.weechat.commands</code> before version 4.3.0) restricts the commands that a relay client can execute.\n<br>\nWith the \"weechat\" protocol, a client can also request any info with the command \"info\". Each scripting plugin adds an info executing the source code received as argument: \"python_eval\", \"perl_eval\", \"ruby_eval\", \"lua_eval\", etc. These infos were not restricted.\n<br>\nIf at least one scripting plugin is loaded, a client could then execute any code with the rights of the user running WeeChat, and receive its output, even if the only command allowed is for example <code>/msg</code>.\n<br>\nThe client must be authenticated with the relay password, unless empty passwords are allowed (option <code>relay.network.allow_empty_password</code>, off by default). With the default value of the option <code>relay.network.commands</code> (<code>*,!quit</code>), the client is already allowed to run such commands, so only users who restricted the commands are concerned.\n<br>\nThe \"api\" protocol is not concerned.\n<br>\nWith the fix, the infos with a name ending with \"_eval\" are refused.")
    # Translators: WSA-2026-67
    gettext_noop("The option <code>relay.network.commands</code> (<code>relay.weechat.commands</code> before version 4.3.0) restricts the commands that a relay client can execute.\n<br>\nThis restriction was checked only when the data received from the client is a command, and not when it is text sent to a buffer. In a buffer displaying the output of a command (for example opened with <code>/exec -n</code>), the text received is executed as a system command.\n<br>\nIf such a buffer is opened, a client of a relay with \"api\" or \"weechat\" protocol could then execute any system command with the rights of the user running WeeChat, even if the command <code>/exec</code> is not allowed.\n<br>\nThe client must be authenticated with the relay password, unless empty passwords are allowed (option <code>relay.network.allow_empty_password</code>, off by default). With the default value of the option <code>relay.network.commands</code> (<code>*,!quit</code>), the client is already allowed to run such commands, so only users who restricted the commands are concerned.\n<br>\nWith the fix, the restriction also applies to the commands executed by a buffer when it receives text, and the text sent to an exec buffer is executed with the command <code>/exec</code>.")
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
    # Translators: WSA-2026-37
    gettext_noop("The relay plugin keeps the data of an incomplete websocket frame received from a client connected with a websocket, or from a remote relay (command <code>/remote</code>), until the whole frame is received. Since versions 4.9.2 and 4.10.0, a frame is limited to 8 MB.\n<br>\nEach time data was received, the whole partial frame was copied twice (concatenated with the new data, then saved again if the frame was still incomplete).\n<br>\nAs WeeChat receives at most 4 KB at a time, a client sending a frame of 8 MB in many small parts forces WeeChat to copy up to 8 MB thousands of times, which blocks WeeChat for seconds, and each new part of an incomplete frame costs copies of up to 8 MB, until the client is disconnected (option <code>relay.network.auth_timeout</code>, 60 seconds by default).\n<br>\nAny remote user able to connect to the relay port, without knowing the relay password, can freeze WeeChat and cause high CPU usage, by sending such data repeatedly, on several connections at the same time (option <code>relay.network.max_clients</code>, 5 by default).\n<br>\nLikewise, a malicious or compromised remote relay, or an attacker on a connection without TLS, can freeze the connected WeeChat clients.\n<br>\nWith the fix, the new data is added to the partial frame without copying it, and the allocated size is doubled when needed, so that the frame is copied only a few times.")
    # Translators: WSA-2026-36
    gettext_noop("The relay plugin keeps the data received from a client until the end of line in a partial message: with the <code>irc</code> and <code>weechat</code> protocols (text lines), and while reading an HTTP request (websocket handshake and <code>api</code> protocol). This partial message is limited to 8 MB since version 4.10.0 for HTTP requests and since version 4.10.1 for text lines.\n<br>\nEach time data was received, the whole partial message was scanned again (to compute its length, add the new data and search the end of line), even once the limit of 8 MB was reached and the new data ignored. While reading an HTTP request, the rest of the data was also copied after each line of method and headers.\n<br>\nAs WeeChat receives at most 4 KB at a time, a client sending a long line in many small parts forces WeeChat to scan up to 8 MB thousands of times, which blocks WeeChat for seconds, then each new part costs a full scan of 8 MB, until the client is disconnected (option <code>relay.network.auth_timeout</code>, 60 seconds by default).\n<br>\nAny remote user able to connect to the relay port, without knowing the relay password, can freeze WeeChat and cause high CPU usage, by sending such data repeatedly, on several connections at the same time (option <code>relay.network.max_clients</code>, 5 by default).\n<br>\nWith the fix, the length of the partial message is stored, only the new data is scanned, and the lines of an HTTP request are parsed without copying the rest of the data.")
    # Translators: WSA-2026-51, WSA-2026-52
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Allow only trusted IP addresses to connect to relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Remove the relays if they are not used, see: <code>/help relay</code></li>\n</ul>")
    # Translators: WSA-2026-50
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Allow only trusted IP addresses to connect to relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Remove the relays with \"api\" protocol if they are not used, see: <code>/help relay</code></li>\n</ul>")
    # Translators: WSA-2026-55
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Check the conditions of triggers, bars and custom bar items (<code>/fset conditions</code>): in a condition, do not start an operand with a sub-expression between parentheses followed by text, for example use <code>${tg_message} x</code> instead of <code>(${tg_message}) x</code></li>\n  <li>Disable or delete the triggers using such a condition, see: <code>/help trigger</code></li>\n</ul>")
    # Translators: WSA-2026-58
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only to trusted remote relays (command <code>/remote</code>)</li>\n  <li>Disable the mouse (<code>/mouse disable</code>) and do not use the cursor mode (command <code>/cursor</code>) on bars displaying text received from the network, to prevent a crash on focus</li>\n</ul>")
    # Translators: WSA-2026-65
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only to trusted remote relays (command <code>/remote</code>)</li>\n  <li>Do not enable local execution of commands in remote buffers (command <code>/remote togglecmd</code>)</li>\n</ul>")
    # Translators: WSA-2026-60
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only to trusted remote relays (command <code>/remote</code>)</li>\n  <li>Do not merge buffers of remote relays with other buffers</li>\n  <li>Do not change the type of a merged buffer to free content (command <code>/buffer set type free</code> or scripts)</li>\n</ul>")
    # Translators: WSA-2026-64
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only to trusted remote relays (command <code>/remote</code>)</li>\n  <li>Do not use completion in buffers of remote relays</li>\n</ul>")
    # Translators: WSA-2026-59
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only to trusted remote relays (command <code>/remote</code>)</li>\n  <li>Hide the nicklist bar when displaying remote buffers: <code>/bar hide nicklist</code></li>\n  <li>Do not use option names that are not colors in the colors of nicks and nick prefixes (for example option <code>irc.color.nick_prefixes</code>)</li>\n</ul>")
    # Translators: WSA-2026-49
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Connect only to trusted remote relays, see: <code>/help remote</code></li>\n  <li>Use a secure connection (URL starting with \"https://\") with verification of the certificate, see: <code>/help relay.remote.xxx.url</code> and <code>/help relay.remote.xxx.tls_verify</code></li>\n  <li>Remove the remote relays if they are not used, see: <code>/help remote</code></li>\n</ul>")
    # Translators: WSA-2026-54
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Disable the IRC capability <code>message-tags</code> on servers, for example: <code>/set irc.server_default.capabilities \"*,!message-tags\"</code> (then reconnect to the servers), see: <code>/help irc.server_default.capabilities</code></li>\n  <li>Restrict the access to the relay ports, see: <code>/help relay.network.allowed_ips</code> and <code>/help relay.network.bind_address</code></li>\n  <li>Clear the buffers if WeeChat becomes slow after messages with many tags have been received, see: <code>/help buffer</code></li>\n</ul>")
    # Translators: WSA-2026-56
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Disable the conversion of log file names to lower case: <code>/set logger.file.name_lower_case off</code></li>\n  <li>Make sure the replacement char does not contain a directory separator, for example: <code>/set logger.file.replacement_char \"_\"</code></li>\n  <li>In the masks (<code>/fset logger.*mask*</code>), do not use a local variable alone as a directory level, for example use <code>irc/$server/chan_$channel/%Y-%m.weechatlog</code> instead of <code>irc/$server/$channel/%Y-%m.weechatlog</code></li>\n  <li>Keep the charset plugin loaded</li>\n</ul>")
    # Translators: WSA-2026-42
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Do not accept files sent with DCC by unknown users, and do not accept them automatically, see: <code>/help xfer.file.auto_accept_files</code> and <code>/help xfer.file.auto_accept_nicks</code></li>\n  <li>Disable the automatic resume of files: <code>/set xfer.file.auto_resume off</code></li>\n  <li>Unload the Xfer plugin and do not load it on startup, see: <code>/help plugin</code> and <code>/help weechat.plugin.autoload</code></li>\n</ul>")
    # Translators: WSA-2026-61
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Do not merge a group of merged buffers into another buffer: unmerge the buffers first (command <code>/buffer unmerge</code>)</li>\n  <li>Scroll to the bottom of the window (key <kbd>Alt</kbd>+<kbd>End</kbd>) before merging a group of merged buffers into another buffer</li>\n</ul>")
    # Translators: WSA-2026-37
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Do not use the relay, see: <code>/relay list</code> and <code>/help relay</code></li>\n  <li>Restrict the IP addresses allowed to connect to the relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Listen only on a local address or a UNIX domain socket, and connect through a VPN or an SSH tunnel, see: <code>/help relay.network.bind_address</code> and <code>/help relay</code></li>\n  <li>Connect only to trusted remote relays, and disconnect from the others: <code>/remote disconnect &lt;name&gt;</code>, see: <code>/help remote</code></li>\n  <li>Use TLS to connect to the remote relays (URL starting with <code>https://</code>), see: <code>/help remote</code></li>\n</ul>")
    # Translators: WSA-2026-36
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Do not use the relay, see: <code>/relay list</code> and <code>/help relay</code></li>\n  <li>Restrict the IP addresses allowed to connect to the relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Listen only on a local address or a UNIX domain socket, and connect through a VPN or an SSH tunnel, see: <code>/help relay.network.bind_address</code> and <code>/help relay</code></li>\n</ul>")
    # Translators: WSA-2026-45
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Enable the TLS verification if the server has a valid certificate, see: <code>/help irc.server_default.tls_verify</code></li>\n  <li>For a self-signed certificate: add the certificate of the server to the trusted certificates and enable the TLS verification (the name in the certificate must match the address of the server), see: <code>/help weechat.network.gnutls_ca_user</code></li>\n</ul>")
    # Translators: WSA-2026-57
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Keep the option <code>irc.server.xxx.autojoin_dynamic</code> disabled (default value) for all servers: <code>/set irc.server_default.autojoin_dynamic off</code> and <code>/unset irc.server.*.autojoin_dynamic</code></li>\n  <li>Use TLS for connections to IRC servers</li>\n  <li>Before restarting WeeChat or reloading files, check that there is no line longer than 16 KB in the configuration files, for example with this shell command in the WeeChat config directory: <code>awk 'length > 16000 {print FILENAME \": \" FNR}' *.conf</code></li>\n</ul>")
    # Translators: WSA-2026-63, WSA-2026-62
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Remove all relays with \"irc\" protocol (command <code>/relay del</code>)</li>\n  <li>Set a strong relay password (option <code>relay.network.password</code>), give it only to trusted clients and do not allow empty passwords (option <code>relay.network.allow_empty_password</code>)</li>\n  <li>Restrict the IP addresses allowed to connect to the relay (option <code>relay.network.allowed_ips</code>)</li>\n</ul>")
    # Translators: WSA-2026-66
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Remove all relays with \"weechat\" protocol (command <code>/relay del</code>)</li>\n  <li>Unload all scripting plugins (command <code>/plugin unload</code>)</li>\n  <li>Set a strong relay password (option <code>relay.network.password</code>), give it only to trusted clients and do not allow empty passwords (option <code>relay.network.allow_empty_password</code>)</li>\n  <li>Restrict the IP addresses allowed to connect to the relay (option <code>relay.network.allowed_ips</code>)</li>\n</ul>")
    # Translators: WSA-2026-40
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Unload the Guile scripts, see: <code>/guile list</code> and <code>/help guile</code></li>\n  <li>Unload the Guile plugin and do not load it on startup, see: <code>/help plugin</code> and <code>/help weechat.plugin.autoload</code></li>\n</ul>")
    # Translators: WSA-2026-41
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Unload the PHP scripts, see: <code>/php list</code> and <code>/help php</code></li>\n  <li>Unload the PHP plugin and do not load it on startup, see: <code>/help plugin</code> and <code>/help weechat.plugin.autoload</code></li>\n</ul>")
    # Translators: WSA-2026-44
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Use TLS to connect to the IRC server (this protects only against an attacker altering the connection), see: <code>/help irc.server_default.tls</code></li>\n  <li>Disable the capability <code>batch</code>, for example: <code>/set irc.server_default.capabilities \"*,!batch\"</code> (then reconnect to the servers)</li>\n</ul>")
    # Translators: WSA-2026-43
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Use TLS to connect to the IRC server, see: <code>/help irc.server_default.tls</code></li>\n  <li>Use another SASL mechanism (for example <code>plain</code> with TLS, or <code>external</code>), see: <code>/help irc.server_default.sasl_mechanism</code></li>\n</ul>")
    # Translators: WSA-2026-48
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Use a long and random relay password, see: <code>/help relay.network.password</code></li>\n  <li>Allow only trusted IP addresses to connect to relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Remove the relays with \"irc\" protocol if they are not used, see: <code>/help relay</code></li>\n</ul>")
    # Translators: WSA-2026-47
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Use a strong relay password (and TOTP for the \"api\" protocol), see: <code>/help relay.network.password</code> and <code>/help relay.network.totp_secret</code></li>\n  <li>Allow only trusted IP addresses to connect to relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Remove the relays with \"irc\" and \"api\" protocols if they are not used, see: <code>/help relay</code></li>\n</ul>")
    # Translators: WSA-2026-46
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Use a strong relay password and TOTP, see: <code>/help relay.network.password</code> and <code>/help relay.network.totp_secret</code></li>\n  <li>Allow only trusted IP addresses to connect to relay, see: <code>/help relay.network.allowed_ips</code></li>\n  <li>Remove the relay with \"api\" protocol if it is not used, see: <code>/help relay</code></li>\n</ul>")
    # Translators: WSA-2026-39
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Use a strong relay password and do not allow empty password, see: <code>/help relay.network.password</code> and <code>/help relay.network.allow_empty_password</code></li>\n  <li>Enable TOTP for the relay, see: <code>/help relay.network.totp_secret</code></li>\n  <li>Restrict the IP addresses allowed to connect to the relay, see: <code>/help relay.network.allowed_ips</code></li>\n</ul>")
    # Translators: WSA-2026-53
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Use only the official scripts repository with HTTPS (default value), see: <code>/help script.scripts.url</code></li>\n  <li>Do not install, remove or change the autoload of a script with a comma, a space or a control char in its name, or with a name starting with \"-\"</li>\n  <li>Disable the download of scripts if it is not used, see: <code>/help script.scripts.download_enabled</code></li>\n</ul>")
    # Translators: WSA-2026-38
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Use relays bound to a server (<code>irc.&lt;server&gt;</code>) instead of a relay <code>irc</code> without server, see: <code>/relay list</code> and <code>/help relay</code></li>\n  <li>Use a strong relay password and do not allow empty password, see: <code>/help relay.network.password</code> and <code>/help relay.network.allow_empty_password</code></li>\n  <li>Restrict the IP addresses allowed to connect to the relay, see: <code>/help relay.network.allowed_ips</code></li>\n</ul>")
    # Translators: WSA-2026-34
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Cancel the pending offers from unknown users in the xfer buffer (<code>/xfer</code>), with the input <code>c</code> on the selected line</li>\n  <li>If DCC is not used, unload the xfer plugin: <code>/plugin unload xfer</code>, and do not load it on startup, see: <code>/help weechat.plugin.autoload</code></li>\n</ul>")
    # Translators: WSA-2026-67
    gettext_noop("There are multiple ways to mitigate this issue:\n<ul>\n  <li>Close all exec buffers, and do not use the option <code>-n</code> of command <code>/exec</code></li>\n  <li>Unload the exec plugin (command <code>/plugin unload exec</code>)</li>\n  <li>Set a strong relay password (option <code>relay.network.password</code>), give it only to trusted clients and do not allow empty passwords (option <code>relay.network.allow_empty_password</code>)</li>\n  <li>Restrict the IP addresses allowed to connect to the relay (option <code>relay.network.allowed_ips</code>)</li>\n</ul>")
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
    # Translators: WSA-2026-40
    gettext_noop("Uncaught Exception")
    # Translators: WSA-2026-43, WSA-2026-29
    gettext_noop("Uncontrolled Resource Consumption")
    # Translators: WSA-2026-24
    gettext_noop("Unload relay plugin with command: /plugin unload relay and see: <code>/help weechat.plugin.autoload</code>.")
    # Translators: WSA-2026-20, WSA-2026-19, WSA-2026-18
    gettext_noop("Unload relay plugin with command: <code>/plugin unload relay</code> and see: <code>/help weechat.plugin.autoload</code>.")
    # Translators: WSA-2026-17, WSA-2026-16, WSA-2026-15, WSA-2026-7
    gettext_noop("Unload xfer plugin with command: <code>/plugin unload xfer</code> and see: <code>/help weechat.plugin.autoload</code>.")
    # Translators: WSA-2026-39
    gettext_noop("Untrusted Pointer Dereference")
    # Translators: WSA-2012-2
    gettext_noop("Untrusted command for function hook_process could lead to execution of commands, because of shell expansions (so the problem is only caused by some scripts, not by WeeChat itself).")
    # Translators: WSA-2026-61, WSA-2026-42, WSA-2026-14, WSA-2026-13
    gettext_noop("Use After Free")
    # Translators: WSA-2026-42
    gettext_noop("Use after free and high CPU usage when DCC ACCEPT is received twice for a resumed file.")
    # Translators: WSA-2026-61
    gettext_noop("Use after free and memory leak when a group of merged buffers is merged into another buffer.")
    # Translators: WSA-2017-2
    gettext_noop("Use of invalid pointer in build of log filename.")
    # Translators: WSA-2026-14
    gettext_noop("Use-after-free and double free when a remote relay sends an event with an array as body.")
    # Translators: WSA-2026-13
    gettext_noop("Use-after-free in the irc plugin when a batched message disconnects the server.")
    # Translators: WSA-2026-2
    gettext_noop("WeeChat uses non-constant time password/hash comparison in the Relay plugin and in TOTP validation.\n<br>\nThis could allow an attacker to guess a password, a hash or a TOTP and bypass relay authentication.")
    # Translators: WSA-2026-49
    gettext_noop("When WeeChat is connected to a remote relay (command <code>/remote</code>, \"api\" protocol), the lines received in a buffer with free content were displayed at the line number sent by the remote, without any check.\n<br>\nTo display a line, WeeChat creates all the empty lines before it in the buffer. A single message with a big line number (for example 2147483646) makes WeeChat create about two billion empty lines: WeeChat freezes and uses all the available memory, until it is killed by the system.\n<br>\nThis can be triggered only by the remote relay WeeChat is connected to (or by an attacker able to change the data on the network, if the connection to the remote is not secured with TLS).\n<br>\nWith the fix, a line received after lines not received yet is ignored, so that the empty lines created are only the ones sent by the remote. All the lines of buffers with free content are now requested when connecting to the remote.")
    # Translators: WSA-2026-64
    gettext_noop("When WeeChat is connected to a remote relay with the command <code>/remote</code>, the buffers of the remote are created locally, with the local variables received from the remote.\n<br>\nThe buffer local variable \"completion_default_template\" contains the default completion template of the buffer, and WeeChat evaluates its content when a completion is made. This variable was accepted from the remote like any other variable.\n<br>\nA malicious remote could then have any expression evaluated on the client, as soon as the user presses the key <code>Tab</code> to complete a word in a buffer of this remote. If a scripting plugin like Python is loaded, the expression can execute code (for example with <code>${info:python_eval,...}</code>), with the rights of the user running WeeChat.\n<br>\nOnly users connected to a remote relay with the command <code>/remote</code> are concerned.\n<br>\nWith the fix, the local variable \"completion_default_template\" is ignored when it is received from a remote.\n<br>\nA variable received before the upgrade is kept by the command <code>/upgrade</code>: if WeeChat was connected to an untrusted remote, it must be restarted, or the buffers of this remote must be closed.")
    # Translators: WSA-2026-65
    gettext_noop("When WeeChat is connected to a remote relay with the command <code>/remote</code>, the keys defined in the buffers of the remote are received and bound locally in the remote buffers. By default, their commands are sent to the remote.\n<br>\nAfter the user has enabled the local execution of commands in a remote buffer (command <code>/remote togglecmd</code>, default key: <code>Alt</code>+<code>Ctrl</code>+<code>l</code>), the commands of these keys were executed locally as well.\n<br>\nA malicious remote could then bind a commonly used key to any WeeChat command, including <code>/exec</code> which runs system commands with the rights of the user running WeeChat. The command was executed when the user pressed this key in the remote buffer.\n<br>\nWith the fix, the commands of keys defined in a remote buffer are always sent to the remote, and never executed locally.")
    # Translators: WSA-2026-28
    gettext_noop("When a DCC file transfer is resumed (option <code>xfer.file.auto_resume</code>, enabled by default), WeeChat sends a DCC RESUME message with the size of the partial file already received, and the remote peer replies with a DCC ACCEPT message containing the position to resume from.\n<br>\nThe position received in DCC ACCEPT is not checked against the position sent by WeeChat, and it replaces it:\n<ul>\n  <li>With a position equal to the file size, the transfer is immediately marked as successfully completed: the truncated partial file is kept as if it was complete, and its temporary suffix (option <code>xfer.file.download_temporary_suffix</code>) is removed.</li>\n  <li>With any other position, the data received is appended to the partial file at the wrong offset, so the file received is corrupted.</li>\n</ul>\nThe transfer is identified only by its port, so a DCC ACCEPT message sent by another IRC user knowing the port can have the same effect.\n<br>\nIn addition, the position received in DCC RESUME and DCC ACCEPT is not parsed strictly: an invalid value is not rejected, and when sending a file, a position greater than or equal to the file size is accepted.")
    # Translators: WSA-2026-35
    gettext_noop("When a WeeChat color code with an invalid background color (number 17 to 99) is displayed, WeeChat reads and writes memory outside of its color tables, which can crash WeeChat.\n<br>\nWeeChat color codes are removed from IRC and DCC chat messages, but not from lines received from a remote relay (command <code>/remote</code>): a malicious or compromised remote, or an attacker on a connection without TLS, can crash the connected WeeChat clients.")
    # Translators: WSA-2026-13
    gettext_noop("When a batch message is received and one of the messages causes a disconnection from the server, the remaining messages are reading data that is already freed.")
    # Translators: WSA-2026-62
    gettext_noop("When a client of an \"irc\" relay sends a message to a channel, the Relay plugin sends the signal \"irc_input_send\" to the IRC plugin, with fields separated by semicolons: server, channel, options, tags and text of the message. The option \"user_message\" ensures that the text is sent as a message to the channel, and never executed as a command.\n<br>\nThe channel name received from the client was added in this signal without checking if it contains semicolons, and the fields before the text were truncated to 1023 bytes. With a long channel name ending with semicolons, the option \"user_message\" was removed from the signal, and the text of the message was executed as a command if it starts with a command char (for example <code>/</code>).\n<br>\nA client connected to an \"irc\" relay could then execute any WeeChat command, including <code>/exec</code> which runs system commands with the rights of the user running WeeChat, whereas such a client must be able to send only IRC messages.\n<br>\nThe client must be authenticated with the relay password, unless empty passwords are allowed (option <code>relay.network.allow_empty_password</code>, off by default). The option <code>relay.network.commands</code> does not protect against this issue, since it is used only with \"api\" and \"weechat\" protocols.\n<br>\nWith the fix, the signal is not truncated any more, and a message sent to a channel with a semicolon in the name is refused: an error is returned to the client.")
    # Translators: WSA-2026-42
    gettext_noop("When a file receive is resumed, WeeChat sends a DCC RESUME and waits for the DCC ACCEPT of the sender; the xfer stayed in status \"connecting\" after the DCC ACCEPT was received, so the same DCC ACCEPT received again started the connection a second time.\n<br>\nFor an active receive, a second child process was started: both processes write to the same file (corrupted file), and the pipe of the first process stayed hooked, which caused a high CPU usage once the first process has exited, then a use after free when the xfer is removed from the xfer list (for example with keys <code>r</code> or <code>p</code> in the xfer buffer). For a passive receive, the first hook of the socket was never removed, with the same use after free.\n<br>\nA remote user can trigger this issue by sending a file with DCC that the user accepts (manually or automatically with options <code>xfer.file.auto_accept_files</code> or <code>xfer.file.auto_accept_nicks</code>) while a partial file with the same name exists in the download directory (the remote user can create it with a previous aborted transfer), the resume being enabled by default (option <code>xfer.file.auto_resume</code>), then by answering the DCC RESUME with two DCC ACCEPT.\n<br>\nWith the fix, a DCC ACCEPT received for a xfer which has already received it is ignored, and an error is displayed.")
    # Translators: WSA-2026-61
    gettext_noop("When a group of merged buffers was merged into another buffer, only the mixed lines of the target buffer were freed: the old mixed lines of the merged group were never freed (memory leak on each merge).\n<br>\nIf a window was scrolled in this group, its scroll position kept a pointer to these old lines; after the lines of the buffers were freed (for example with the command <code>/buffer clear</code> or when the oldest lines are removed because of option <code>weechat.history.max_buffer_lines_number</code>), the next scroll or display of the window read freed memory and WeeChat could crash.\n<br>\nThe issue can be triggered with the command <code>/buffer merge</code>, by applying a layout (command <code>/layout</code>), or by scripts merging buffers.\n<br>\nWith the fix, the old mixed lines of the merged group are freed, which also resets the scroll position of windows pointing to these lines.")
    # Translators: WSA-2026-52
    gettext_noop("When a header was repeated in an HTTP request received by a relay, its values were merged, and for headers <code>Accept-Encoding</code> and <code>Sec-WebSocket-Extensions</code>, the whole merged value was parsed again on each new line: the time spent grows with the square of the number of lines.\n<br>\nThe headers are parsed before the password is checked, and the connection is not closed when the request is refused: a client that does not know the relay password can send many requests with thousands of repeated headers, each one keeping WeeChat busy for a long time. WeeChat is blocked during this time: the interface, the IRC connections and the other relay clients do not respond.\n<br>\nThis can be triggered only if a relay is configured (none by default), by any client able to connect to its port.\n<br>\nWith the fix, only the value of the new line is parsed for these headers, with the same result.")
    # Translators: WSA-2026-51
    gettext_noop("When a relay client opened a websocket connection with header <code>Sec-WebSocket-Protocol</code>, the list of sub-protocols sent by the client was never freed.\n<br>\nWith the \"weechat\" and \"irc\" protocols, the websocket connection is accepted before the client sends the password: a client that does not know the relay password can open many connections with a long list of sub-protocols, each leaking more than one megabyte of memory, until WeeChat uses all the available memory and is killed by the system. With the \"api\" protocol, the password is checked first, so only an authenticated client can trigger the leak.\n<br>\nThis can be triggered only if a relay is configured (none by default), by any client able to connect to its port.\n<br>\nWith the fix, the list of sub-protocols is freed after the websocket handshake.")
    # Translators: WSA-2026-50
    gettext_noop("When a relay client sent an HTTP request with parameters in the path (for example <code>GET /api/buffers?lines=10</code>), the list of parameters was never freed.\n<br>\nThe path is parsed as soon as the request is received, before the password is checked, and the connection is not closed when the request is refused: a client that does not know the relay password can send many requests with a long list of parameters, each leaking more than one megabyte of memory, until WeeChat uses all the available memory and is killed by the system.\n<br>\nThis can be triggered only if a relay with \"api\" protocol is configured (none by default), by any client able to connect to its port.\n<br>\nWith the fix, the list of parameters is freed after each request.")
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
    # Translators: WSA-2026-47
    gettext_noop("When several messages were received at once from a relay client, the messages after the one that disconnected the client were still processed.\n<br>\nWith the \"irc\" protocol, a command <code>USER</code> without server or a wrong password disconnects the client and closes its socket; a later command <code>PASS</code> with the right password in the same data set the client back to connected, without socket. The same applied to the \"api\" protocol, with an HTTP request using a wrong password followed by a websocket upgrade with the right password.\n<br>\nSuch a client is never removed, can not be disconnected, and counts in the maximum number of clients (option <code>relay.network.max_clients</code>, 5 by default): a few connections are enough to refuse all new clients on the relay port until WeeChat is restarted. With the \"irc\" protocol, more passwords could also be tried after a failed authentication, in the same data.\n<br>\nThis can be triggered only by a relay client that knows the relay password, and only if a relay with \"irc\" or \"api\" protocol is configured (none by default).\n<br>\nWith the fix, the messages, HTTP requests and websocket frames received after the disconnection of a client are ignored, and the status of a disconnected client can not be changed back to connected.")
    # Translators: WSA-2026-45
    gettext_noop("When the IRC server option <code>tls_fingerprint</code> is set, the certificate of the server must match one of the fingerprints, and the other checks on the certificate (option <code>tls_verify</code>) are not performed.\n<br>\nBut when the server option <code>tls_verify</code> is off, a certificate that does not match the fingerprint was accepted: only an error was displayed in the server buffer, and the connection continued.\n<br>\nThe same happened when the evaluated fingerprint was invalid (for example a typo or a wrong length), or when the server sent no certificate.\n<br>\nAn attacker able to intercept the connection could present any certificate, and then read and modify all the IRC traffic, including the server password and the SASL credentials.\n<br>\nOnly users with server options <code>tls_fingerprint</code> set and <code>tls_verify</code> off are affected (<code>tls_verify</code> is on by default); this configuration is used to connect to a server with a self-signed or invalid certificate.\n<br>\nWith the fix, a certificate that does not match the fingerprint, an invalid fingerprint, or no certificate received always stops the connection, whatever the value of option <code>tls_verify</code>.")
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
    # Translators: WSA-2026-43
    gettext_noop("With the SASL mechanisms SCRAM (<code>scram-sha-1</code>, <code>scram-sha-256</code> and <code>scram-sha-512</code>), WeeChat computes a salted password with PBKDF2, using the iteration count sent by the server (up to 1,000,000 iterations, which can take about one second).\n<br>\nThe IRC server could make WeeChat compute the salted password many times: by sending the same server-first message several times in an exchange, by sending <code>AUTHENTICATE +</code> to start a new exchange at any time (even when no SASL authentication was started by WeeChat, or after the numeric <code>900</code>), by acknowledging the capability <code>sasl</code> with <code>CAP ACK</code> without request, or by removing and adding again the capability <code>sasl</code> so that WeeChat requests it again.\n<br>\nAs WeeChat is single-threaded, the whole client was blocked (all buffers and servers) as long as the server sent such messages.\n<br>\nThis can be triggered by a malicious IRC server, or by an attacker able to alter the connection if TLS is not used.\n<br>\nOnly users with a SCRAM SASL mechanism configured are affected (the default SASL mechanism is <code>plain</code>).\n<br>\nWith the fix, only one exchange is accepted per SASL authentication started by WeeChat, with only one server-first message, the SASL authentication is started on <code>CAP ACK</code> only if WeeChat requested the capability <code>sasl</code>, and this capability is requested automatically only once per connection (it can still be requested again with commands <code>/auth</code> or <code>/cap req</code>).")
    # Translators: WSA-2026-44
    gettext_noop("With the capability <code>batch</code> (requested by default), the end of each batch received from the IRC server made WeeChat check all the pending batches, and search the parent of each batch in the list of batches.\n<br>\nBatches with themselves or a batch started after them as parent, or with a parent never ended, were never processed and stayed in the list during one hour: with N such batches, each batch end cost N searches in a list of N batches.\n<br>\nAs WeeChat is single-threaded, the whole client was blocked (all buffers and servers) for minutes with a few hundred kilobytes received from the server.\n<br>\nThis can be triggered by a malicious IRC server, or by an attacker able to alter the connection if TLS is not used, without any user action, with the default configuration.\n<br>\nWith the fix, the parent of a batch is found when the batch starts, the batches with themselves or a batch started after them as parent are processed, and the number of open batches is limited to 1000 per server (a batch started beyond this limit is ignored, its messages are processed immediately).")
    # Translators: WSA-2026-46
    gettext_noop("With the relay \"api\" protocol over websocket, a client can send an array of requests in a single message (up to 8 MB), and all the requests are executed at once.\n<br>\nEach request <code>POST /api/sync</code> removes and creates again the hooks used to synchronize the client. During the execution of the requests, the removed hooks are kept until the end, and the search of the position of a new hook and the check of a hook pointer were walking the whole list of hooks: the cost was quadratic in the number of requests.\n<br>\nAs WeeChat is single-threaded, the whole client was blocked (all buffers and servers) for a very long time with one large message.\n<br>\nThis can be triggered only by a relay client authenticated with the \"api\" protocol (password, and TOTP if enabled).\n<br>\nWith the fix, the position of a new hook and the check of a hook pointer are searched from the end of the lists, and an array of requests is limited to 100 requests (an array with more requests is rejected with an error, and no request is executed).")
    # Translators: WSA-2026-48
    gettext_noop("With the relay \"irc\" protocol, the password received from a client in the command <code>PASS</code> is checked against the option <code>relay.network.password</code>, but a wrong password was ignored: the client was rejected only when commands <code>NICK</code> and <code>USER</code> were received, and only if no command <code>PASS</code> received before had the right password.\n<br>\nSo a single connection could send thousands of commands <code>PASS</code> (in a single write), followed by <code>NICK</code> and <code>USER</code>, and be authenticated if any of the passwords was right, without knowing which one. The \"irc\" protocol does not support TOTP.\n<br>\nA client that guesses the password gets full control of the IRC connections through the relay: send messages and commands as the user, read the channels and private messages.\n<br>\nAny remote user able to connect to a relay port with \"irc\" protocol can try passwords this way, without knowing the relay password. No relay is configured by default.\n<br>\nWith the fix, the client is disconnected with a password error as soon as a wrong password is received in command <code>PASS</code>, and the next messages received from the client (in the same data) are ignored: a single password is checked per connection.")
    # Translators: WSA-2026-15, WSA-2026-6
    gettext_noop("Write of DCC file received outside of configured download path.")
    # Translators: WSA-2026-11
    gettext_noop("Write of logger file outside of configured path.")
    # Translators: WSA-2026-42, WSA-2026-34, WSA-2026-30, WSA-2026-28, WSA-2026-17, WSA-2026-16, WSA-2026-15, WSA-2026-7, WSA-2026-6
    gettext_noop("Xfer")
    # Translators: WSA-2013-3
    gettext_noop("You can remove all relays of type \"irc\", see <code>/help relay</code>.")
    # Translators: WSA-2017-2
    gettext_noop("You can unload the logger plugin, thus stopping recording of all buffers: <code>/plugin unload logger</code>.")
