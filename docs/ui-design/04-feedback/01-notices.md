# Notices

::: basics
A notice is a small card in the bottom right corner of the page. It tells you how an action went, for example that a Test was saved or that a delete failed. You can go on working while it shows.

::: details
A notice, which the code calls a toast, tells you the result of an action without stopping your work. It confirms a success, warns you, reports an error or gives you information. The notices work the same in every part of WAVE.

Success and info notices close by themselves. Error and warning notices stay until you close them, also when you go to another page, so you never miss a failure.

::: design
**REQ-5.2.1.19** Toast notifications for user feedback

Toast notifications provide non-blocking feedback messages that inform users about the outcome of their actions without interrupting workflow. They confirm successful operations, warn about potential issues, report errors, or convey informational messages. Success and info toasts leave by themselves; error and warning toasts stay, also across pages, until the user closes them, so a failure is never missed. The toast system enables the application to communicate with users in a consistent, unobtrusive manner across all features.
:::

## What a notice shows

::: basics
A notice has an icon, a short message and a cross to close it. Some notices also have a button for an action, such as 'View execution'.

::: details
| Part | What it does |
|---|---|
| Icon | Its shape and its color show the [kind of notice](#the-four-kinds). The left edge of the notice has the same color. The rest of the notice looks the same for every kind. |
| Message | Says in a few words what happened. |
| Description | Adds detail when the message needs it. |
| Action button | Does something about the message and closes the notice. An example is 'View execution' when WAVE refuses a delete. Not every notice has one. |
| Cross | Closes the notice. It is pale until the pointer is on it. |
| Time bar | A thin bar at the bottom edge that shows the time left. Only success and info notices have one. |

For example, you delete three environments on the page [Environments](../../guide/14-settings/index.md#environments). The message is then `Environments Deleted`, and the description is `3 environments were deleted.` A copy of several environments shows `Environments Duplicated`, and an import shows `Import Complete`.

::: design
**REQ-5.2.1.19**

**Component Anatomy**: A toast notification consists of four primary elements working together. The icon provides immediate visual recognition of the message type through semantic color and shape. The message area contains the primary text conveying the notification content, kept concise for quick scanning. An optional description provides additional context when needed. The dismiss button, a subtle close icon that becomes more prominent on hover, closes the toast; it shows on a single toast, and on every toast once the pile is open and stands still. A success or info toast also has a thin bar along its bottom edge that shows the time left until it closes by itself.

**Action Button**: A toast's action button, such as `View execution` on a refused delete, shows and works on the front card at rest too; only the dismiss button waits for the open stack.

A click on the action button also closes the toast.
:::

## The four kinds

::: basics
The color tells you the kind of notice: green for success, amber for a warning, red for an error and cyan for information.

::: details
| Kind | Color | What it tells you |
|---|---|---|
| Success | Green | An action worked, such as a save or a delete. |
| Info | Cyan | Something to know that is neither a success nor a problem. |
| Warning | Amber | Something may need your attention, but you can go on. |
| Error | Red | Something failed, and you need to know it or act on it. |

The color shows on the left edge and on the icon. The background and the text are the same for every kind.

::: design
**REQ-5.2.1.19**

**Toast Variants**: Four semantic variants communicate different message types. All share one neutral surface: the elevated background, the primary text color and a thin default border. The variant shows in the color of the left edge and of the icon only. Success toasts use green tones to confirm completed operations like saves, deletions, or successful connections. Warning toasts employ amber colors to alert users about potential issues that may require attention but do not prevent continued use. Error toasts display in red to indicate failures requiring user awareness or action. Info toasts use cyan tones for neutral informational messages that neither confirm success nor indicate problems.

| Variant | Left edge and icon |
|---------|--------------------|
| Success | `--color-success-text` |
| Warning | `--color-warning-text` |
| Error | `--color-error-text` |
| Info | `--color-info-text` |

**Visual Integration**: The toast component derives its visual properties from the design system to ensure consistency across the application. The following table maps component elements to design system tokens:

| Element | Property | Token |
|---------|----------|-------|
| Container | Width | 320px to 400px |
| Container | Padding | `space-4` (16px) |
| Container | Border radius | `rounded-lg` (8px) |
| Container | Shadow | `shadow-lg` |
| Container | Background | `--color-bg-elevated` |
| Container | Text color | `--color-text-primary` |
| Container | Border | 1px `--color-border-default` |
| Container | Left edge | 4px in the variant's text color |
| Title | Font weight | `font-semibold` (600) |
| Message text | Font size | `text-sm` (14px) |
| Message text, no title | Font weight and color | `font-medium` (500), `--color-text-primary` |
| Message text under a title | Font weight and color | `font-normal` (400), `--color-text-muted` |
| Icon | Size | `icon-md` (18px) |
| Icon | Color | The variant's text color |
| Dismiss button | Size | 20px target |
| Dismiss button | Color | `--color-text-muted` |
| Dismiss button hover | Color and background | `--color-text-primary` on `--color-bg-subtle` |
| Open stack gap | Spacing | `space-2` (8px) |
| Pile at rest | Offset per card | `space-2` (8px) up and left, 3 cards seen |
| Line between the groups | Height and color | 1px, `--color-border-default`, `space-2` (8px) above and below |
| Time bar | Height and color | 2px, semantic text color at 50% opacity |
:::

## Several notices at once

::: basics
Several notices lie in a pile, with the newest in front. Move the pointer onto the pile to open it and read them all. Move it away, and the pile closes.

::: details
One notice shows as a single card. More notices lie in a pile that takes little room. The newest is in front, and you see up to three cards, each one a little up and to the left of the one before it.

When none of the three newest is an error or a warning, the second card shows the newest error that waits. With no error, it shows the newest warning. So a red or amber edge always tells you that something waits.

Move the pointer onto the pile, or go to it with the keyboard, and it opens into a stack:

- Every notice shows in full.
- Success and info notices are at the top. Errors and warnings are at the bottom, below a thin line.
- In each group, the newest is at the bottom.
- A stack that is taller than the browser window scrolls.

An error does not move when a success notice above it closes. The stack closes again when both the pointer and the keyboard focus have left it.

An action button works on the front card of a closed pile too.

::: design
**REQ-5.2.1.19**

**Positioning and Stacking**: Toasts appear in the bottom-right corner of the viewport, positioned 16 pixels from both edges to maintain visual breathing room. One toast shows as a single card. Several toasts lie in one pile that takes little room, and open into a stack when the user wants to read them.

| State | When | What shows |
|-------|------|------------|
| Pile | At rest | The newest toast in front and up to 3 cards in all, each one behind standing 8 pixels up and to the left of the one before it. When no error or warning is among these 3, the second card is the newest error, or the newest warning when there is no error, so its red or amber edge shows that something waits |
| Open stack | While the pointer or the keyboard focus is on the pile | Every toast in full, 8 pixels apart: success and info toasts above, error and warning toasts at the bottom, a thin line between the two groups when both are there. In each group the newest is at the bottom. A stack taller than the window scrolls |

Because errors and warnings stand at the bottom, an error never moves when a success toast leaves. The stack closes into the pile when both the pointer and the focus have left it.
:::

## How many notices stay open

::: basics
At most five errors and warnings and five success and info notices are open at the same time. When one more comes, an old one leaves. When the same error comes again, it shows only once.

::: details
At most five errors and warnings and five success and info notices are open at the same time. When a sixth one comes, one of the same group leaves:

::: design
**REQ-5.2.1.19**

**How Many Toasts**: At most 5 error and warning toasts and 5 success and info toasts are open at once.

::: details design
| A sixth toast | What leaves |
|---------------|-------------|
| In the error and warning group | The oldest warning; the oldest error only when all five are errors |
| In the success and info group | The oldest toast of the group |

::: details
An error or a warning can come again with the same title and text while its notice is open. The old notice then fades out, and the new one comes in at the bottom of the stack. So you see that the second try failed too, and the message shows only once.

::: design
**The Same Error Again**: When an error or warning comes again with the same kind, title and text while its toast is open, the open toast fades out and the new one comes in at the bottom of the stack. The user sees that the retry failed too, and the same message never shows twice.
:::

## How long a notice stays

::: basics
A success or info notice closes after 5 seconds. Its bar shows the time left. Hold the pointer on it to stop the time. A warning or an error stays until you close it.

::: details
A success or info notice closes after 5 seconds, unless the notice sets another time. The notice that confirms an [undo or a redo](../../guide/05-workbench/08-undo-and-redo.md) closes after 3.5 seconds. The bar at the bottom edge gets shorter with the time left.

The time stops for every notice while the stack is open, or while the pointer is on a single notice. So you can read a long message without a hurry.

A warning or an error stays until you close it, so it has no bar.

::: design
**REQ-5.2.1.19**

**Auto-Dismissal**: Only success and info toasts close by themselves, after 5000 milliseconds unless the message sets its own time; undo and redo confirmations take 3500. This duration provides sufficient time for users to read the message while preventing notification accumulation. The time bar shrinks with the time left. While the stack is open, or the pointer is on a single toast, time and bar stand still for every toast, so users can read longer messages without racing against auto-dismissal. Error and warning toasts have no time and no bar.
:::

## Close a notice

::: basics
Click the cross on a notice to close it. When there is a pile, open it first, and each notice shows its own cross.

::: details
A single notice always shows its cross. In a pile, the crosses show when the stack is open and stands still. Click the cross to close that notice, and the other notices move to fill the gap. No button closes all notices at once.

You can also use the keyboard:

| Key | What it does |
|---|---|
| `Tab` | Goes to the crosses, from the top of the stack to the bottom. The first one opens the pile. |
| `Enter` or `Space` | Closes the notice and goes to the next cross. |

A screen reader reads an error out at once. It reads the other notices when it has finished what it is saying.

::: design
**REQ-5.2.1.19**

**Interaction Behavior**: Users close a toast by clicking its dismiss button; there is no button that closes all. The dismiss button appears at reduced opacity initially, increasing opacity on hover to indicate interactivity without creating visual clutter. When a toast is dismissed, remaining toasts in the stack reposition smoothly to fill the gap, maintaining visual continuity.

**Keyboard and Screen Readers**: The Tab key reaches the dismiss buttons in stack order, top to bottom, and the first one it reaches opens the pile. Enter or Space on a dismiss button closes that toast and moves focus to the next one. Errors are announced at once as alerts, the other toasts politely as status messages.
:::

## When WAVE cannot reach its server

::: details
While WAVE cannot reach its server, the message `Backend offline. Reconnecting…` with the button 'Retry' sits in the same corner. The notices then move up and stand above it, so a notice never covers 'Retry'. When the connection is back, the notices return to their place.

::: design
**REQ-5.2.1.19**

**Toasts and the Backend Offline Pill**: While the server cannot be reached, the "Backend offline. Reconnecting…" pill with its Retry button sits in the same bottom-right corner, 16 pixels from the right and bottom edges. While the pill shows, the pile at rest and the open stack both rise to start 12 pixels above it, keeping the same 16-pixel right edge, so no toast ever covers the pill or takes a click meant for Retry. When the pill goes away, the toasts return to their normal place.
:::

## When an action fails

::: basics
When an action fails, a notice gives you the reason. The page stays, and so do your edits. When you started the action in an open window, the reason shows in that window.

::: details
A failed action never takes the page away. The rows of a list stay, and so do your edits on the page of a Suite, a Regression or a Function. The place where you started the action decides [where the failure shows](04-blocked-pages.md#where-a-failure-shows):

- **On the page**: An error notice gives the reason.
- **In an open window**: The error line of that window gives the reason.

The notice names the action that failed:

| What you did | Message of the notice |
|---|---|
| Delete one item or several | `Delete Failed` |
| Duplicate | `Duplicate Failed` |
| Export | `Export Failed` |
| Stop a run | `Stop Failed` |
| Run again, also when WAVE cannot load what the run needs | `Re-run Failed` |
| Save a Test before you open another one, or save the members or the details of an item | `Save Failed` |
| Open a connection profile to edit it | `Profile Not Opened` |

When you delete or duplicate several items and WAVE refuses some, [one notice names them](../../guide/10-organize-tests/01-lists.md#delete-from-a-list).

An action can work, and the page can then fail to load again. That is a failed load, not a failed action. The page then shows its error or [is blocked](04-blocked-pages.md).

::: design
The rules for a failed action stand at the end of [Motion](#motion).
:::

## Motion

::: details
A new notice slides up and fades in, in 0.3 seconds. A closed notice fades out where it stands, in 0.2 seconds. The other cards then move to their new places in 0.22 seconds.

When your system is set to [reduce motion](../03-design-system/02-type-spacing-and-motion.md#turn-motion-off), notices only fade and nothing slides. The time bar still gets shorter, because it shows time.

::: design
**REQ-5.2.1.19**

**Animation Behavior**: Toasts animate into view with a combined slide and fade effect. On appearance, the toast slides upward from below its final position while simultaneously fading from transparent to opaque over 300 milliseconds. The easing function follows the standard ease-out curve for natural deceleration. On dismissal, the toast fades out where it stands over 200 milliseconds using ease-in for smooth exit. When the pile opens or closes, and when a toast leaves, the other cards move to their new place in 220 milliseconds. These animations provide clear visual feedback about toast lifecycle without distracting from primary content.

**Reduced Motion Support**: When the user has indicated a preference for reduced motion through their operating system settings, single toasts, the pile and the stack only fade. The slide component of animations is removed entirely, leaving only a brief opacity transition; the time bar still shrinks, because it shows time and not movement. This respects user preferences while maintaining functional feedback about toast lifecycle.

**REQ-5.2.1.19** Failed Actions

A failed action reports where the user made it, and the page they work on stays (LIST-26). On a list the rows stay on screen; on the Suite, Regression and Function pages the edits stay too, and no banner appears under the header.

**Where It Shows**: An action started on a page shows an error toast with the reason. An action started from an open window shows on that window's own error line. A change that landed while only the reload after it failed is a failed page load, never a failed action: it shows the error or blocked state of the page (15.11.3).

| Action | Toast title |
|--------|-------------|
| Delete, one or many | `Delete Failed` |
| Duplicate | `Duplicate Failed` |
| Export | `Export Failed` |
| Stop | `Stop Failed` |
| Re-run, or loading what it needs | `Re-run Failed` |
| Save of a Test before a switch, of a member list or of details | `Save Failed` |
| Loading a Profile to edit it | `Profile Not Opened` |

A bulk action that was refused for some items names them in one toast (REQ-5.2.1.35 Refused Items of a Bulk Action).

**Environment Notifications**: Every notification of the Environments page carries a title, like those of the other lists. One item reads in the singular, such as `1 environment was deleted.`

| Action | Title | Text |
|--------|-------|------|
| Bulk duplicate | `Environments Duplicated` | `3 environments were duplicated.` |
| Bulk delete | `Environments Deleted` | `3 environments were deleted.` |
| Import | `Import Complete` | `Import completed successfully` |
:::
