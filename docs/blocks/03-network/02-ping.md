# Ping

::: basics
Ping checks whether a host answers on the network, the way the `ping` command does. It sends echo requests to one host, waits for the replies and measures how long they take.

For example, put it at the start of a Test, to check that a machine answers before other Blocks use it.

::: details
Ping sends ICMP echo requests to one host and reports which of them came back, the way the `ping` command does. The Block passes or fails on a rule that you choose. Use it for these things:

- Check that a machine answers before other Blocks use it.
- Measure the round-trip time and the loss.
- Find the largest packet that a path carries.

Most settings do the same as a flag of `ping`. Each Block pings one host, so use one Block for each host.

::: design
**REQ-3.4.1.9** Network tools (ping, nc)

The Ping block sends ICMP echo requests to one host and reports what came back, the way `ping` does.

**Purpose and Locus**: Ping works like `ping` (PING-1). Every setting maps to a ping flag, is named for it and takes ping's default; the only settings WAVE adds are Pass when and Log Output. The block takes one Host, as `ping` takes one destination: there is no host list, no host range and no sweep, because a sweep is `fping`, a different tool (PING-2). It runs on the WAVE host, and on a remote host when placed inside a Remote Execution body, where it is remotable and carries the R badge. It has no SSH tunnel support, because a port-forward carries TCP and ICMP is not TCP. One core, written against the Python standard library only, runs the block on the WAVE host and travels inside the remote bundle, so the block behaves the same on both (PING-14). No third-party ICMP library is used, because the block must run from the pushed bundle on a host where WAVE installs nothing. The block's documentation page carries one version, 1.0.0.

**REQ-3.3.4.4** Ping tests for reachability

A reachability test is the Ping block (REQ-3.4.1.9): it sends echo requests to one host and reports which of them came back, and the block passes or fails on a stated rule.
:::

## Set up a ping

::: basics
Type the name or the IP address of the host. You can leave the other settings as they are: Ping then sends four requests, one second apart, and has 30 seconds for the whole Block.

::: details
| Setting | What it does | Default | Limits |
|---|---|---|---|
| Host | The one host to reach, as a name or an IP address. It is required. | Empty | |
| Count | How many requests to send, as `ping -c` does. | 4 | 1 to 1000 |
| Interval (seconds) | The time between two requests, as `ping -i` does. | 1 | 0.2 or more |
| Packet size (bytes) | The bytes of data in each request, as `ping -s` does. Over IPv4, the packet on the network is 28 bytes larger, and over IPv6 48 bytes. | 56 | 0 to 65507 |
| Timeout | The number of seconds that the whole Block can take. | 30 | A whole number above 0 |
| Pass when | The [rule that decides](#choose-when-the-block-passes) whether the Block passes. | Any reply | |
| Log Output | Writes each reply to the [Console](#console-output) as it arrives. | Off | |

'Timeout' limits the whole Block, whatever 'Count' and 'Interval (seconds)' need. The time to look up the host counts too. When the time runs out, the Block ends there and fails. The Console still shows what it measured until then.

When you stop the run, the Block ends at once. This also holds while it looks up the host, or waits for a reply or for the next request.

When you type a number outside its limits, WAVE marks it and refuses to save the Test or the Function. It never changes what you typed. It checks the value of an expression, or an empty value, only when the Block runs.

To repeat a ping until a machine answers, use a [Wait Until](../02-controls/08-wait-until.md). It repeats a Block until a condition holds.

::: design
**REQ-3.4.1.9**

**Rows**: The top rows stand ungrouped in the order Host, Count, Interval (seconds), Packet size (bytes), Timeout, Pass when and Log Output (PING-6). Host names the one host to reach, a name or an IP address, and is required. Count, ping's `-c`, is 4 by default and runs from 1 to 1000 (PING-12). Interval (seconds), ping's `-i`, is 1 by default and must be at least 0.2. Packet size (bytes), ping's `-s`, is 56 by default, ping's own default, and runs from 0 to 65507, the most an ICMP echo payload can carry; the packet on the wire is 28 bytes larger over IPv4. Timeout is 30 seconds by default and must be positive. Pass when decides what counts as success (PING-3): Any reply, the default and ping's own exit rule, passes when at least one echo is answered; All replies passes when every request sent was answered; At least N replies reveals Minimum replies, an integer, 1 by default, from 1 to Count; and At least X% replies reveals Minimum rate (%), a number, 100 by default, from 0 to 100. What counts as an answer, and how each choice resolves against the counts, is set out under REQ-3.3.4.4 Ping tests for reachability, in [Replies and loss](#replies-and-loss) and [Choose when the Block passes](#choose-when-the-block-passes). There is no max-allowed-loss setting: the Condition block already does thresholds, and ping has no such flag. There is no run-forever mode either, because the Wait Until control already repeats a block until a condition holds (PING-13). Log Output, off by default, writes each reply to the run console as it lands.

Over IPv6, the packet is 48 bytes larger than Packet size (bytes).

**Timeout**: Timeout is the real bound on the whole block, whatever Count and Interval would otherwise take, and it covers resolving the Host as well (PING-6). When it runs out the block ends there, and what was measured up to that point is still reported: Summary and Replies carry the requests that were sent and the replies that came back.

**Stopping**: Stop ends the block at once, whatever it is doing: resolving the Host, waiting between requests, or waiting for a reply.
:::

## Choose when the Block passes

::: basics
With the default, one reply is enough. You can also ask for every reply, for a number of replies, or for a percentage.

::: details
'Pass when' has these choices:

| Pass when | The Block passes when | More to set |
|---|---|---|
| Any reply (the default) | At least one request was answered. `ping` has the same rule. | |
| All replies | Every request that was sent was answered. | |
| At least N replies | The number of answered requests reaches 'Minimum replies'. | 'Minimum replies': a whole number from 1 to 'Count', 1 by default |
| At least X% replies | The answered share reaches 'Minimum rate (%)'. | 'Minimum rate (%)': a number from 0 to 100, 100 by default |

When the rule does not hold, the Block fails. Each rule has its own message and [reason](#failure-reasons).

'Minimum replies' can be equal to 'Count', but not higher. An empty 'Count' counts as 4. When you type a higher number, the field shows `Minimum replies cannot exceed Count`. WAVE then refuses to save the Test or the Function, with the message `Setting 'min_replies' of block 'ping' must be at most the value of setting 'count' ({count}), got {value}`.

To check the loss against a limit of your own, use a [condition](../02-controls/01-conditions.md) after the Block.

::: design
**REQ-3.3.4.4**

**Pass Rule**: Pass when decides the verdict against those counts (PING-3). Any reply, the default and ping's own rule, passes when one or more requests were answered. All replies passes only when nothing was lost: every request that was sent was answered. At least N replies passes when the answered count reaches Minimum replies. At least X% replies passes when the answered share reaches Minimum rate (%). A failed rule fails the block with reason NoReply, NotAllReplied, TooFewReplies or RateTooLow, with the messages listed under REQ-3.4.1.9 Network tools, in [Failure reasons](#failure-reasons); under Record and continue, Summary and Replies still carry what was measured (PING-9).

In the Block's window, a Minimum replies above Count shows `Minimum replies cannot exceed Count`.
:::

## Replies and loss

::: basics
A request that gets no reply is lost. Ping reports the loss as a percentage of the requests that it sent.

::: details
A request is answered when its own echo reply comes back while the Block still runs. A reply that arrives after the Block has ended does not count.

A request is lost in both of these cases:

- No reply comes back before the Block ends.
- An ICMP error comes back instead of a reply. For example, a router can send an error when a request never reached the host. So an answer from a router never counts as an answer from the host.

After the last request, the Block waits one more second for replies, or 'Interval (seconds)' when that is longer. It ends earlier when every request has its answer, or when 'Timeout' runs out.

The loss is the share of the sent requests that were not answered. When 'Timeout' ends the Block early, only the requests that it did send count. For example, a Block has 'Count' 4, sends 2 requests and gets 1 reply. It then reports 2 sent, 1 received and a loss of 50 percent.

::: design
**REQ-3.3.4.4**

**What Counts as an Answer**: A host has answered a request when an echo reply carrying the sequence number that was sent comes back while the block is still running; a reply that arrives after the block has ended does not count. A request is unanswered when no reply comes back within the time the block had, or when an ICMP error arrives instead of a reply. Both are loss. An ICMP error is recorded with its own detail in the Replies status column, naming the error and the address that sent it, and it is still loss (PING-15), so a router answering `time exceeded` on behalf of a host that was never reached never reads as the target being reachable. A request answered by an ICMP error, and one refused on the machine as too large while Don't fragment is on, is also counted in the `+N errors` of the summary line, as ping counts it, on the WAVE host and inside a Remote Execution body alike.

After the last request, the Block waits for replies for one second, or for Interval (seconds) when that is longer. It ends earlier when every request has its answer, or when Timeout runs out.

**Loss**: Loss percent is the requests that went unanswered as a share of the requests that were sent. When Timeout cuts the block short, the share is taken against the requests the block actually sent, not against the Count that was asked for, so a block that sent 2 of 4 requests and had one of them answered reports 2 sent, 1 received and 50 percent loss. The run log prints that share the way ping prints it, `50%`, and one answered request of three reads `66.6667%`.
:::

## Advanced settings

::: details
The group 'Advanced' is closed at first:

| Setting | What it does | Default |
|---|---|---|
| IP version | 'Auto' takes the first address that the lookup of the host returns. 'IPv4' and 'IPv6' force that kind of address, as `ping -4` and `ping -6` do. | Auto |
| TTL | How many hops a request can take, from 1 to 255, as `ping -t` does. Empty uses the default of the operating system. | Empty |
| Don't fragment | Sends each packet whole or not at all, as `ping -M do` does. | Off |
| Source address | The local IP address that the requests leave from, as `ping -I` does. It takes an address, never the name of a network interface. | Empty |

Turn on 'Don't fragment' to find the largest packet that the path to a host carries, its MTU. When a packet does not fit, the Block fails, and the message tells the size that does fit.

::: design
**REQ-3.4.1.9**

**Advanced**: The Advanced group is collapsed and holds four settings (PING-7). IP version selects Auto, the default, IPv4 or IPv6, ping's `-4` and `-6`, and forces the family the Host resolves to. TTL, ping's `-t`, is empty by default and runs from 1 to 255; it sets how many hops a request may take. Don't fragment, ping's `-M do`, is off by default and makes the block the standard MTU probe: a packet that does not fit the path is not broken up, so the path reports the size that does fit. Source address, ping's `-I`, is empty by default and chooses which local address the echo requests leave from. It takes an address and never an interface name (PING-8), because binding to an interface needs a capability the block refuses to require, while binding to an address does not.

With Auto, the Block uses the first address that the lookup of the Host returns. An empty TTL uses the default of the operating system.
:::

## Where the ping starts

::: basics
Ping runs on the WAVE host, the machine that WAVE runs on. Put it inside a Remote Execution to ping from a remote host. The result is about the path from the machine where the Block runs.

::: details
| Where the Block is | What it tests |
|---|---|
| In the flow of a Test | The path from the WAVE host to the host that you ping |
| Inside a [Remote Execution](../04-remote/04-remote-execution.md) | The path from the remote host to the host that you ping |

The two results can differ. Inside a Remote Execution, the Block shows the badge `R` and works the same as on the WAVE host. WAVE installs nothing on the remote host for it. An [SSH tunnel](../04-remote/02-ssh-tunnels.md) cannot carry a ping, because it carries only TCP. To check a port through a tunnel, use [Netcat](03-netcat.md#ssh-tunnels-and-remote-hosts).

Ping never needs root or `sudo`, on any machine. But the operating system must allow echo requests from users without special rights. When it does not, the Block fails at once and sends nothing. The message names the machine and the one setting to change there, `net.ipv4.ping_group_range`. Ping never tries a TCP connection instead.

::: design
**REQ-3.3.4.4**

**Where Reachability Is Measured**: Reachability is a statement about the machine the block ran on, not about WAVE. A block that runs on the WAVE host reports the path from the WAVE host to the target. Inside a Remote Execution body the same block reports the path from the execution host to the target, and the two can differ, which is the point of running it there (PING-1).

**REQ-3.4.1.9**

**Remote Execution**: Inside a Remote Execution body Ping runs on the remote host and carries the R badge (PING-1), with the same core as on the WAVE host, run from the pushed bundle (PING-14), so the echo requests leave the remote host. Validation still runs on WAVE before the request leaves. The privilege check runs on the execution host and names that host when it refuses (PING-5). A remote block is stopped the way every other remote block is.

**Privilege**: The block never needs root on any machine (PING-4). It sends its echo requests over the operating system's unprivileged ICMP datagram path. A raw socket is used only when the process already holds the capability for one, and is never requested: there is no sudo, no setuid, and no silent fallback to a TCP connect, which would report reachability without an ICMP packet ever leaving. A machine that refuses the unprivileged path fails the block at once, before any request is sent (PING-5). The message names the machine the block ran on, the WAVE host or the execution host by name, and the one setting to change on that machine. Flood mode is not offered, because `ping -f` is the one ping capability that genuinely needs privilege (PING-13).
:::

## Outputs and failures

::: basics
Later Blocks can use the result: whether the ping passed, a table with the totals and a table with a row for each request. When the ping fails, the Block fails. You can also choose to record the failure and go on.

::: details
Later Blocks can use these [outputs](../../guide/06-variables/10-block-outputs.md):

| Output | What it holds |
|---|---|
| Success | True when the rule in 'Pass when' held. |
| Summary | A table with one row: the totals of the ping. |
| Replies | A table with one row for each request. |
| Error | The message of the failure. It is there only with 'Record and continue'. |
| Reason | The [kind of failure](#failure-reasons). It is there only with 'Record and continue'. |

These are the columns of 'Summary':

| Column | What it holds |
|---|---|
| `sent`, `received` | How many requests went out, and how many were answered. |
| `loss_percent` | The loss, in percent. |
| `rtt_min_ms`, `rtt_avg_ms`, `rtt_max_ms` | The shortest, the average and the longest round-trip time, in milliseconds. |
| `rtt_mdev_ms` | The standard deviation of the round-trip times. It tells how steady they were. |

These are the columns of 'Replies':

| Column | What it holds |
|---|---|
| `seq` | The sequence number of the request. |
| `source`, `bytes`, `ttl` | The source address, the number of bytes and the TTL. |
| `time_ms` | The time in milliseconds. |
| `status` | What happened to the request: answered, timed out, or an ICMP error with the address that sent it. When 'Don't fragment' blocked the packet, it holds the size that the path carries. |

'On error', in the group 'Failure Handling', decides what a failure during the run does:

- 'Fail the block' (the default): The Block fails with an error.
- 'Record and continue': The Block finishes, and 'Success' is false. 'Error' and 'Reason' tell what went wrong. 'Summary' and 'Replies' hold what was measured until the failure.

WAVE checks the settings before the Block runs, also for a Block that runs on a remote host. It refuses a wrong setting with one of these messages, whatever you set in 'On error':

::: design
**REQ-3.4.1.9**

**Outputs and Failure Handling**: Success, a Boolean, is always an output and reads true when the pass rule held (PING-9). Summary, a Table, is always an output and holds exactly one row, with the columns `sent`, `received`, `loss_percent`, `rtt_min_ms`, `rtt_avg_ms`, `rtt_max_ms` and `rtt_mdev_ms`. It is a Table rather than a Map because the summary is mostly read in the run log, where a table prints the way ping's own summary lines do (PING-10). The round-trip mdev column is kept because it is the only measure of how steady the latency was, and the block's documentation page explains in plain words that it is the standard deviation of the round-trip times (PING-11). Replies, a Table, is always an output and holds one row per request, with the columns `seq`, `source`, `bytes`, `ttl`, `time_ms` and `status`. The status column carries the ICMP detail (PING-15): answered, timed out, the ICMP error with the address that sent it when a router replied instead of the target, or the discovered path MTU when Don't fragment blocked the packet; an ICMP error is loss, as set out under REQ-3.3.4.4 Ping tests for reachability, in [Replies and loss](#replies-and-loss). Error and Reason are outputs only while On error is Record and continue, the shared output core. The Failure Handling group's On error setting decides what a run-time failure does: Fail the block, the default, makes the failure a block error. Saving a Test or a Function already refuses a literal Minimum replies above a literal Count while Pass when is At least N replies, on the canvas Save and on every recipe tool, with `Setting 'min_replies' of block 'ping' must be at most the value of setting 'count' ({count}), got {value}`; a Count left unset counts as 4, and Minimum replies equal to Count passes. The check before the run below still holds the same rule, and only a value that comes from an expression reaches it. Validation refuses a misconfigured block on WAVE before it runs, wherever it runs and whatever On error says:

::: details design
| Failure | Message |
|---------|---------|
| Host is missing or blank | `Missing required parameter: host` |
| Count is not a whole number | `Parameter 'count' must be an integer` |
| Count is outside 1 to 1000 | `Parameter 'count' must be between 1 and 1000` |
| Interval is not a number | `Parameter 'interval' must be a number` |
| Interval is below 0.2 | `Parameter 'interval' must be at least 0.2` |
| Packet size is not a whole number | `Parameter 'packet_size' must be an integer` |
| Packet size is outside 0 to 65507 | `Parameter 'packet_size' must be between 0 and 65507` |
| Timeout is not a whole number | `Parameter 'timeout' must be an integer` |
| Timeout is zero or negative | `Parameter 'timeout' must be positive` |
| Pass when is At least N replies and Minimum replies is missing or blank | `Missing required parameter: min_replies` |
| Minimum replies is not a whole number | `Parameter 'min_replies' must be an integer` |
| Minimum replies is below 1 or above Count | `Parameter 'min_replies' must be between 1 and {count}` |
| Pass when is At least X% replies and Minimum rate (%) is missing or blank | `Missing required parameter: min_rate` |
| Minimum rate (%) is not a number | `Parameter 'min_rate' must be a number` |
| Minimum rate (%) is outside 0 to 100 | `Parameter 'min_rate' must be between 0 and 100` |
| TTL is set and is not a whole number | `Parameter 'ttl' must be an integer` |
| TTL is set and is outside 1 to 255 | `Parameter 'ttl' must be between 1 and 255` |
| Source address is set and is not an IP address | `Parameter 'source_address' must be an IP address` |
| Don't fragment or Log Output is not true or false | `Parameter '{name}' must be a boolean` |
| Pass when, IP version or On error holds a value outside its choices | `Parameter '{name}' must be one of: {values}; Actual value was '{value}'.` |

::: details
WAVE checks 'Minimum replies' and 'Minimum rate (%)' only while 'Pass when' uses them. It removes the spaces around 'Host' and 'Source address', so a value of only spaces counts as empty.

::: design
Only the settings in effect are validated: Minimum replies is checked only while Pass when is At least N replies, and Minimum rate (%) only while Pass when is At least X% replies. Host and Source address are read with the spaces around them removed, so a value of spaces only counts as blank.
:::

## Failure reasons

::: basics
The error message says what went wrong. For example, WAVE did not find the host by its name, or no reply came back.

::: details
These failures happen while the Block runs, so 'On error' decides what they do. With 'Record and continue', 'Error' holds the message and 'Reason' holds the reason. In a message, 'The execution host' is the remote host.

::: design
**REQ-3.4.1.9**

A failure while the block runs follows On error and carries the reason shown:

::: details design
| Failure | Message | Reason |
|---------|---------|--------|
| The machine refuses an unprivileged ICMP socket | `{The WAVE host / The execution host '{host}'} may not send ICMP echo requests: the operating system refused an unprivileged ICMP socket. Add this machine's group to net.ipv4.ping_group_range.` | `Unprivileged` |
| The Host does not resolve, or does not resolve within Timeout | `Cannot resolve host '{host}'` | `Unresolved` |
| IP version is IPv4 or IPv6 and the Host has no address of that family | `Host '{host}' has no {IPv4/IPv6} address` | `Unresolved` |
| Source address cannot be used to send | `Cannot send from source address '{address}': {operating system's own text}` | `Source` |
| Don't fragment is on and the packet does not fit the path | `A {n}-byte packet does not fit the path to {host}: the path is {mtu} bytes` | `TooLarge` |
| Timeout runs out before Count requests have been sent and answered | `Ping did not finish within {n} seconds` (singular "second" when {n} is 1) | `Timeout` |
| Pass when is Any reply and nothing answered | `No reply from {host}` | `NoReply` |
| Pass when is All replies and at least one request went unanswered | `{received} of {sent} requests answered` | `NotAllReplied` |
| Pass when is At least N replies and fewer answered | `{received} of {sent} requests answered, fewer than the {min_replies} required` | `TooFewReplies` |
| Pass when is At least X% replies and the rate was lower | `{rate}% of requests answered, below the {min_rate}% required` | `RateTooLow` |

::: design
Under Record and continue the block finishes: Success reads false, Error carries the message, Reason carries the reason above, and Summary and Replies still carry what was measured.
:::

## Console output

::: basics
When the ping ends, the Console shows its totals, as the `ping` command prints them. Turn on 'Log Output' to see each reply as it arrives.

::: details
Each ping that sent a request ends with a summary in the [Console](../../guide/09-run-and-debug/07-console.md), as `ping` prints it. A Block that fails shows it too:

`3 packets transmitted, 1 received, +2 errors, 66.6667% packet loss, time <n>ms`

- The part `+2 errors` shows only when there is at least one error. It counts the requests that got an ICMP error, and those that were too large with 'Don't fragment' on.
- The loss is as short as it can be, with up to six significant digits: `0%`, `25%` or `33.3333%`, never `0.0%`. The column `loss_percent` and the message about 'Minimum rate (%)' write their numbers in their own form.

With 'Log Output' on, the Console also gets a line for each reply as it arrives, and a warning for each request that was not answered.

When the Block fails before the first request, the Console shows only that failure. This happens when the machine does not allow echo requests, WAVE cannot find the host, or the source address does not work.

::: design
**REQ-3.4.1.9**

**Console Output**: The summary reaches the run log at the end of any run that sent a request, the way ping prints its own summary lines (PING-16); a block that fails before the first request leaves - the machine refusing the socket, the Host not resolving, the Source address not usable - reports that failure alone, as ping does. The summary line prints the loss as ping does, the exact share in its shortest form up to six significant digits: `0%`, `25%`, `100%`, `33.3333%`, `14.2857%`, never `0.0%`. When requests were answered by an ICMP error, or refused on the machine as too large while Don't fragment is on, the line counts them between the received count and the loss, as ping does, and only when there is at least one: `3 packets transmitted, 1 received, +2 errors, 66.6667% packet loss, time <n>ms`, with one such request reading `+1 errors`. The Summary table's `loss_percent` column and the Minimum rate failure message keep their own form, because they are WAVE's data and WAVE's text, not ping's line. Log Output adds one line per reply as it lands, in ping's own per-reply shape, and a warning line for a request that was not answered.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| PING-1 | Ping works like `ping`: every control maps to a ping flag, is named for it and takes ping's default; the only controls WAVE adds are Pass when and Log Output. It sends ICMP echo requests to one host and reports what came back. Runs on the WAVE host and on a remote host inside a Remote Execution body (remotable, R badge). No SSH tunnel support: a port-forward carries TCP, not ICMP |
| PING-2 | One Host per block, as `ping` takes one destination. No host list, no host range, no sweep; a sweep is `fping`, a different tool |
| PING-3 | Pass when selects Any reply (default, ping's own exit rule: success when at least one echo is answered), All replies, At least N replies or At least X% replies. At least N replies reveals Minimum replies; At least X% replies reveals Minimum rate (%). No max-allowed-loss control: the Condition block already does thresholds and ping has no such flag |
| PING-4 | Ping never asks for privilege. It sends over the operating system's unprivileged ICMP datagram path; a raw socket is used only when the process already holds the capability and is never requested. No sudo, no setuid, and no silent fallback to a TCP connect that would report reachability without an ICMP packet leaving |
| PING-5 | A machine that refuses the unprivileged path fails the block at once, before any request is sent. The message names the machine it ran on, the WAVE host or the execution host by name, and the one setting to change on that machine |
| PING-6 | Top rows: Host (required), Count (4), Interval (seconds) (1), Packet size (bytes) (56, ping's own default; the packet on the wire is 28 bytes larger over IPv4), Timeout (30), Pass when, Log Output. Timeout is the real bound on the whole block, whatever Count and Interval would otherwise take |
| PING-7 | A collapsed Advanced group holds IP version (Auto, IPv4, IPv6, ping's `-4` and `-6`), TTL (ping's `-t`, 1 to 255, empty by default), Don't fragment (ping's `-M do`, off) and Source address (ping's `-I`, empty) |
| PING-8 | Source address takes an address, never an interface name: binding to an interface needs a capability the block refuses to require, binding to an address does not |
| PING-9 | Outputs are Success, Summary and Replies. Summary is one row holding sent, received, loss percent and the round-trip minimum, average, maximum and mdev. Replies holds one row per request with its sequence number, source address, bytes, TTL, time in milliseconds and status. Error and Reason follow the shared output core and exist only while On error is Record and continue |
| PING-10 | Summary is a Table rather than a Map because it is mostly read in the run log, where it prints the way ping's own summary lines do |
| PING-11 | The round-trip mdev column is kept, because it is the only measure of how steady the latency was, and the block's documentation page explains in plain words that it is the standard deviation of the round-trip times |
| PING-12 | Bounds: Count 1 to 1000, Packet size 0 to 65507 (the most an ICMP echo payload can carry), Interval at least 0.2 seconds. Timeout is the hard stop regardless of the others |
| PING-13 | No flood mode: `ping -f` is the one ping capability that genuinely needs privilege. No run-forever mode: the Wait Until control already repeats a block until a condition holds |
| PING-14 | One core, written against the Python standard library only, runs the block on the WAVE host and travels inside the remote bundle, so the block behaves the same on both. No third-party ICMP library: the block must run from the pushed bundle on a host where WAVE installs nothing |
| PING-15 | The Replies status column carries the ICMP detail: answered, timed out, the ICMP error with the address that sent it when a router replied instead of the target, or the discovered path MTU when Don't fragment blocked the packet |
| PING-16 | The summary reaches the run log at the end of any run that sent a request, the way ping prints its own summary lines: the loss in ping's shortest form of the exact share (`0%`, `100%`, `33.3333%`), and `+N errors` between the received count and the loss when at least one request got an ICMP error or was refused as too large under Don't fragment (`+1 errors` for one). Log Output adds one line per reply as it lands, in ping's own per-reply shape, and a warning line for a request that was not answered |
| PING-17 | A numeric parameter's bounds are declared once in the parameter schema and are real on both sides: a literal value outside them is flagged on the block in the form, a Test or Function save refuses it (Minimum replies above Count included), and the block's own validation still refuses it when the block runs. A value that is an expression or is blank is not range-checked, because its value is not known until the run, and no value is ever clamped or rewritten: the block is flagged and what the user typed is kept |
| PING-18 | A numeric bound may name another row, so Minimum replies is flagged when it exceeds Count. This is the numeric sibling of the existing enum-ordering rule and carries its own message the same way |
:::
