# Connection to the server

::: basics
For most things, the web app sends the server a request and gets an answer. During a run, a live connection stays open, and the server sends each change at once.

::: details
Two parts of the web app talk to the server. Each one is called a client:

| Client | What it does | Used for |
|---|---|---|
| REST client | Sends one HTTP request and gets one answer. | Reading lists and items, and sending changes to them |
| WebSocket client | Keeps one connection open in both directions. The server sends each change as it happens, so the app does not have to ask. | Live runs on the canvas, debugging and log lines |

The [REST API](../07-rest-api/index.md) and [Runs and live updates API](../07-rest-api/03-runs-and-live-updates.md) pages tell how the server side works.

::: design
**REQ-5.2.1.3** REST API client layer with error handling

The REST API client layer provides a unified abstraction for all HTTP communication between the frontend application and the backend API server, isolating UI components from network complexities while ensuring consistent behavior across all backend interactions.

**REQ-5.2.1.4** WebSocket client for real-time updates

The WebSocket client provides bidirectional, real-time communication between the frontend and backend, enabling instant delivery of execution events, status updates, and system notifications without HTTP polling overhead. This infrastructure supports live flow visualization, real-time dashboards, and interactive debugging where immediate feedback is essential.
:::

## Where the clients sit

::: basics
Two parts of the app talk to the server, and each is called a client. One sends requests, and one holds the live connection. A page asks a client and gets the answer through the shared data.

::: details
Both clients are in the service layer, between the stores and the network. [Layers of the code](index.md#layers-of-the-code) tells about each layer.

- A component asks for a thing of WAVE, such as a Test, and not for an HTTP call. So the way that the app talks to the API can change without a change in the pages.
- Live events also reach a component through the stores, not from the connection itself. A component gets data from both clients in the same way.
- The stores say when data loads and when a request failed. They also keep the place in a list and its loaded data while you visit another page.
- The two clients use the same settings for the address of the server. Each one has its own state of the connection.
- TypeScript types describe each request, answer, page of a list, event and error. A wrong use shows up during development.

::: design
### REST client

**REQ-5.2.1.3**

**Service Layer Position**: The API client resides within the service layer, positioned between state management stores and the network boundary. Components interact through domain-oriented interfaces that express operations in business terms rather than HTTP mechanics, enabling the API implementation to evolve independently without cascading changes throughout the codebase.

**State Integration**: The client coordinates with state management for data fetching and updates. Loading and error states propagate through the state layer for appropriate UI feedback. Pagination state synchronizes with stores to maintain scroll position and loaded data across navigation.

**Type Safety**: TypeScript types for request parameters, response bodies, pagination info, and error structures provide compile-time contract verification, catching mismatches during development and serving as executable API documentation.

### WebSocket client

**REQ-5.2.1.4**

**Service Layer Position**: The WebSocket client operates alongside the REST client within the service layer, sharing backend connectivity configuration while maintaining separate connection state. Components subscribe to event streams through state management rather than WebSocket primitives directly, enabling the transport to evolve independently.

**State Integration**: WebSocket events integrate with state management, updating stores with real-time data that triggers reactive UI updates. The integration ensures components receive updates through the same reactive mechanisms used for REST-fetched data, maintaining consistency in data flow patterns.

**Type Safety**: TypeScript interfaces define all event types, subscription parameters, and connection state structures. Event handlers receive strongly-typed payloads matching backend definitions. Discriminated unions enable exhaustive handling of event categories.
:::

## Send a request

::: basics
The client adds the address of the server and a time limit to a request.

::: details
One place holds the settings of the client: the base address, the default headers and the time limit of 30 seconds. A single request can use its own values, such as a longer time limit for slow work.

When an answer arrives, the client works in this order:

1. It checks the status code.
2. It reads the body in the form that the content type says.
3. It turns the data into the types of the app.

The client can also run hooks before a request and after its answer, for work that its requests share.

::: design
**REQ-5.2.1.3**

**Request Pipeline**: The client maintains centralized configuration for base URL, default headers, timeout thresholds, and retry policies. Individual requests can override these defaults for specific needs such as extended timeouts for long-running operations. The response pipeline validates status codes, parses bodies according to content type, and transforms data into TypeScript domain models.

The default time limit of a request is 30 seconds.

**Request Interceptors**: Lifecycle hooks enable cross-cutting concerns including authentication credential attachment, request/response logging with request ID propagation for debugging, and centralized error handling for common patterns like auth failures or server errors, while the surface that requested the data decides how to show a failure.
:::

## Read an answer

::: basics
Every answer has the same form. It says if the request worked, and it holds the data and an ID of the request. Long lists arrive page by page.

::: details
The server puts each answer into an envelope with these parts:

| Part | What it holds |
|---|---|
| Success flag | Tells if the request worked. |
| Data | What you asked for. |
| Metadata | The time, the version of WAVE and the request ID. |
| Pagination | For lists, the place in the list. |

The client takes the data out of the envelope and hands it on. It keeps the metadata for debugging and for the pages of a list. The request ID goes into error reports, so you can [find the request in the log](../07-rest-api/index.md#find-a-request-in-the-log) of the server.

Long lists come in one of two ways:

- **By page**: The client sends the page number and the page size. The answer holds the total count and the place of this page in the list.
- **By cursor**: Lists that change often use a cursor, which marks a place in the list. The client sends the last cursor to get the next part.

A list shows its pages one by one, or it loads more while you scroll.

::: design
**REQ-5.2.1.3**

**Response Envelope Handling**: The backend returns standardized response envelopes containing success flag, data payload, response metadata (timestamp, API version, request ID), and pagination information for list operations. The client unwraps these envelopes, extracting the data for consumers while preserving metadata for debugging, tracing, and pagination state management. Request IDs propagate through the client for correlation in logging and error reporting.

**Pagination Support**: The client handles both page-based and cursor-based pagination patterns exposed by the backend. For page-based pagination, the client manages page number and page size parameters, extracting total counts and page metadata from responses. For cursor-based pagination used in high-modification endpoints, the client tracks cursor tokens for subsequent page requests. Pagination state integrates with list views to enable infinite scroll, load-more patterns, and traditional page navigation.
:::

## When an item changed in the meantime

::: basics
An item can change while you edit it, such as in another tab. The web app does not check this: the last save wins. A program can ask the API to check.

::: details
The web app does not ask the server to check, so its save replaces what is stored. A program can ask for the check with the header `If-Match`. [REST API](../07-rest-api/index.md#read-an-error) tells how, and for which items it works.

::: design
**REQ-5.2.1.3**

**ETag Support**: For resources supporting optimistic concurrency, the client tracks ETag values from response headers and includes If-Match headers on update requests. When the backend returns 412 Precondition Failed indicating a concurrent modification conflict, the client surfaces this as a specific error type enabling the UI to prompt users to refresh and retry.
:::

## When a request fails

::: basics
A failed request always counts as failed. The app never shows an empty list or a zero in its place. When the server does not answer at all, a notice in the corner tells you.

::: details
The client sorts each failure into a kind:

| Kind | Cause | What can help |
|---|---|---|
| Network error | No connection, or the time limit ran out. | A new try can work. |
| Client error (`4xx`) | Something is wrong with the request. | You change something. `409 Conflict` means that the state of the item does not allow the request, or that the name is taken. `412 Precondition Failed` means that another change came first. |
| Server error (`5xx`) | Something went wrong on the server. | A new try after a wait can work. |

Each error has the same form in the app. It holds the code, the message and the request ID. It can also name the item that was not found, or the fields of a form with a wrong value.

These rules hold for every request of the client, however small:

- **No stand-in values**: The client never returns an empty list, a zero or another value for a request that failed. Such a value would look like an answer of the server, and you would read something false about your data.
- **The page decides**: Only the page that asked knows if it can go on without the data. So this page decides what to show you.

### When the server does not answer

When requests get no answer from the server, the notice 'Backend offline. Reconnecting…' shows in the corner. New requests then fail at once, so the app stays quick. The app checks every 5 seconds if the server is back. Click 'Retry' to check at once. When the server answers, the notice goes and the page reads its data again.

::: design
**REQ-5.2.1.3**

**Error Classification**: Failures are classified into distinct categories with different handling approaches. Network errors from connectivity issues or timeouts indicate environmental problems that may resolve on retry. Client errors (4xx) indicate request problems requiring user intervention, with 412 Precondition Failed requiring specific handling for concurrent modification scenarios and 409 Conflict for state conflicts and duplicate resources. Server errors (5xx) indicate backend issues warranting retry with exponential backoff. The classification determines retry behavior, user messaging, and recovery options.

**Structured Error Handling**: Backend error responses are transformed into a consistent internal format preserving error codes, messages, and validation details. The standardized error envelope from the backend includes field-level validation errors for form feedback, resource identifiers for not-found conditions, and request IDs for support correlation. Error objects carry sufficient context for both programmatic handling and user-facing message generation.

**Failures Are Never Defaults**: A request that fails is reported to its caller as a failure. It is never substituted with an empty collection, a zero, or any other value the caller could read as an answer from the server. Callers routinely draw conclusions from what comes back - that a list is empty, that a count is nil - and a substituted default turns a transport problem into a false statement about the user's data. No request is exempt: how small the result is, or how decorative the thing it feeds, decides nothing, because the surface presents it as fact either way. Deciding what a failure means to the user belongs to the surface that requested it, which is the only layer that knows whether the page can continue without the data.

**Resilience Patterns**: Configurable retry logic handles transient failures with exponential backoff, distinguishing between idempotent operations (GET, PUT, DELETE) that can safely retry and non-idempotent mutations (POST) where retry could cause duplicates. Circuit breaker patterns prevent continued requests to failing endpoints, preserving responsiveness during outages.

When requests reach no server, the app shows 'Backend offline. Reconnecting…' with a button 'Retry'. New requests fail at once until a check of the server, every 5 seconds, gets an answer. The page then reads its data again.
:::

## The live connection

::: basics
The live connection opens when you need it, such as in the Workbench. The app never opens more than one.

::: details
The app connects only when a page needs live data, such as the Workbench. This saves work on the server.

- **One connection**: The app has only one WebSocket client. A second call to connect does nothing while the client is connected or connects. After a lost connection, the app uses the same client again, so the connections never add up.
- **Who connects**: When it connects, the client tells the server what kind of client it is.
- **Session ID**: The connection has a session ID. It stays the same while the client tries to connect again.
- **What you see**: The pages know the state of the connection, so they can show when it is lost and when it is back.

::: design
**REQ-5.2.1.4**

**Connection Lifecycle**: The client manages connection establishment, graceful disconnection, and automatic reconnection after failures. Connection attempts include client type identification for backend tracking. Session identifiers persist across reconnection attempts, allowing the backend to deliver queued messages accumulated during disconnection. Connection state propagates to the UI for appropriate feedback during connectivity transitions.

**Lazy Connection Strategy**: The WebSocket store implements lazy connection - connecting only when needed (e.g., when entering the Workbench page) and disconnecting when leaving. This approach balances server resource usage with responsive real-time updates. The store maintains a single client instance, preventing multiple concurrent connections that could occur during React Strict Mode double-renders or rapid navigation.

**Singleton Client Pattern**: The Zustand store ensures only one WebSocket client instance exists. Calling `connect()` when already connected or connecting returns early. Calling `connect()` when disconnected reuses the existing client if available, reconnecting rather than creating a new instance. This prevents connection proliferation and ensures consistent subscription state.
:::

## Topics

::: basics
The app tells the server which topics it wants, such as the log lines of one run. The server then sends only the events of these topics.

::: details
A topic has a category and often an ID. For example, `log:abc123` carries the log lines of the run with the ID `abc123`. A category alone, such as `variable`, stands for all topics under it. The app sends a message to subscribe and a message to unsubscribe.

[Runs and live updates API](../07-rest-api/03-runs-and-live-updates.md#live-updates) lists the topics and what each one sends.

::: design
**REQ-5.2.1.4**

**Subscription Management**: Clients subscribe to topics organized into several categories: execution events scoped to specific identifiers, system events for status and configuration changes, debug events for breakpoints and stepping, variable events for value monitoring, log events for real-time console output, and error events for failure notifications. Topic subscriptions support hierarchical matching where subscribing to a parent topic (e.g., "execution") receives all child topic events (e.g., "execution:abc123"). Active subscriptions persist locally for restoration after reconnection. Subscription state synchronizes with the backend through explicit subscribe and unsubscribe messages.

**Topic Categories**:

| Category | Topic Pattern | Purpose |
|----------|---------------|---------|
| execution | `execution:{id}` | Execution lifecycle events (started, updated, completed) |
| system | `system:*` | Status and configuration changes |
| debug | `debug:{execution_id}` | Breakpoint hits, stepping events |
| variable | `variable:{execution_id}` | Variable value changes |
| log | `log:{session_id}` | Real-time log entries for console panel |
| error | `error:*` | Failure notifications |
:::

## Messages

::: basics
Each message on the live connection says what happened, when, and with which data.

::: details
Messages are JSON. Each one has the type of the message, the topic, the time and the data.

The client sends only its topics and its answers to pings. It confirms no single message.

The client gives each event to every handler that asked for it. So several parts of a page can use the same event. Each handler gets a function to remove it again.

::: design
**REQ-5.2.1.4**

**Message Protocol**: The client implements the JSON-based protocol handling standardized envelopes with event type, timestamp, sequence number, and payload. The client acknowledges no message. What a broken connection made it miss is made up for by a new read, not by a second delivery.

**Event Dispatch**: Incoming events route to registered handlers based on event type, supporting multiple handlers per type for scenarios where different components respond to the same events. Handler registration returns cleanup functions following established subscription patterns. Event payloads transform into typed domain objects before dispatch.
:::

## When the connection breaks

::: basics
When the live connection breaks, the app connects again by itself. It waits a little longer before each new try. A run that you watch then shows its true state again.

::: details
The client tries to connect again up to 5 times, unless the app ended the connection on purpose. The first wait is about half a second, and each next one is about twice as long. A random part in the wait keeps many clients from coming back at the same moment.

After the fifth try, the client stops, and the [check of the server](#when-the-server-does-not-answer) takes over. The client connects again as soon as the server answers. It keeps the list of its topics and then subscribes to each of them again.

The server sends a ping every 30 seconds, and the client answers with a pong. So the server knows that the client is still there. The client watches the pings too. When it hears nothing for 35 seconds, it closes the connection and connects again.

After each new connection, a Workbench tab that shows a run which is not over [reads the run again](../../guide/13-ai-assistants/03-work-in-the-same-test.md#watch-a-run). You see its true state, also when it ended in the meantime.

When someone [disconnects your session](../../guide/14-settings/07-wave-server-and-sessions.md#disconnect-a-session) in 'Settings', the client does not try again. The app goes to the Dashboard and shows 'Session disconnected' with a button 'Reconnect'.

| Problem | What the client does |
|---|---|
| The network fails | It waits and connects again. |
| The server refuses the connection | It reports an error of its own kind. |
| A message has a wrong form | It reports the error and keeps the connection. |

::: design
**REQ-5.2.1.4**

**Reconnection Strategy**: Automatic reconnection employs exponential backoff with optional jitter to prevent thundering herd scenarios. Attempts continue until successful connection or explicit disconnection request. The client keeps its subscription state across a reconnection and subscribes to each topic again.

The client makes up to 5 attempts. The first wait is about half a second, and each next one is about twice as long. After the last attempt, the check of the server every 5 seconds takes over.

When somebody disconnects the session in Settings, the client does not try again. The app shows 'Session disconnected' with a button 'Reconnect'.

**Heartbeat Protocol**: The client responds to server pings with pongs, maintaining connection liveness. The server pings every 30 seconds. After 35 seconds of silence the client closes the connection and reconnects, well before the server's own limit of 60 seconds, so a connection that died without a word is noticed. The user sees nothing new.

**Read After a Reconnect**: Events sent while the connection was down are not delivered again. A tab whose run is not over subscribes, waits for the confirmation, reads the run and then applies what arrived in between, in order. A read that fails is tried again every 1.5 seconds (REQ-5.2.7.15).

**Error Handling**: Connection errors classify into categories determining recovery actions: network issues trigger backoff reconnection, server rejection surfaces as specific error types, protocol errors log without terminating the connection, and subscription errors propagate to the subscribing component. The classification aligns with REST client patterns for consistency.
:::
