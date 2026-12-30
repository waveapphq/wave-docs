# Loading and empty states

::: basics
WAVE shows you that it is at work while it loads something. When there is nothing to show, it says so and tells you what you can do next.

::: details
While WAVE works, or when there is nothing to show, you see one of these:

| What you see | When it shows |
|---|---|
| A [spinner](#spinners), which is a circle that turns | You started an action, and WAVE does not know how long it takes. |
| A [skeleton](#skeletons), which is a set of plain shapes in the place of the content | WAVE gets data, and the layout of that data is known. |
| An [empty state](#empty-states), which is a short message in the place of the data | There is no data to show. |

::: design
**REQ-5.2.1.20** Loading skeletons and spinners

Loading indicators provide visual feedback during asynchronous operations, maintaining user engagement while content loads. Two complementary patterns address different loading contexts: spinners indicate indeterminate progress for actions with unknown duration, while skeletons preview content structure during data fetching. Together, these components ensure the interface feels responsive and communicates system state clearly.
:::

## Spinners

::: basics
A spinner is a circle that turns. It shows after you start an action, and it goes away when the action is done.

::: details
A spinner is an arc of a circle. It turns clockwise, one full turn each second, until the work is done. It shows where you wait for the end of an action before you go on, such as in a button or a form.

| Size | Where it shows |
|---|---|
| Small | In a line of text and in the cells of a table. |
| Medium | In cards, in the sections of a form, and where a spinner stands alone. |
| Large | On a page that loads, in an empty area, and on a cover that lies over the content. |

The spinner in a button has a size of its own, as [Busy buttons](#busy-buttons) says.

::: design
**REQ-5.2.1.20**

**Spinner Component**: Spinners display a rotating circular indicator that communicates ongoing activity. The spinner consists of a circular track with a partial arc that rotates continuously, creating the perception of motion and progress. This pattern applies to button loading states, form submissions, action confirmations, and any operation where the user initiated an action and awaits completion. Spinners draw attention to the loading state, making them appropriate when the user should wait for completion before proceeding.

**Spinner Anatomy**: The spinner comprises two visual elements. The track forms a complete circle rendered at reduced opacity, providing a reference shape for the motion. The indicator arc spans approximately 270 degrees of the circle, rendered at full opacity with the primary accent color. The arc rotates clockwise continuously, creating the loading animation. This two-element approach provides clear motion perception while maintaining visual elegance.

**Spinner Sizes**: Three size variants accommodate different contexts. The small variant fits within compact elements like inline indicators. The medium variant serves as the default for standalone loading states. The large variant provides emphasis for page-level loading states, overlays and empty content areas.

| Size | Diameter | Stroke Width | Usage |
|------|----------|--------------|-------|
| Small | 16px | 2px | Inline text, table cells; a button gives its spinner its own size (see [Busy buttons](#busy-buttons)) |
| Medium | 24px | 2.5px | Cards, form sections, default standalone |
| Large | 40px | 3px | Page loading, empty states, overlays |

**Spinner Visual Integration**: The spinner uses design system tokens for consistent appearance across themes.

| Element | Property | Token |
|---------|----------|-------|
| Track | Color | `--color-border-default` at 30% opacity |
| Indicator arc | Color | `--color-primary` |
| Animation | Duration | 1000ms |
| Animation | Timing function | `ease-linear` |
| Animation | Iteration | Infinite |
:::

## Busy buttons

::: basics
A button shows a small spinner while it works. Its word stays the same, and you cannot click it again until the work is done.

::: details
Every button in WAVE shows its work in the same way:

- **Word**: The word never changes, so 'Save' stays 'Save' and you see what WAVE does.
- **Spinner**: It takes the place of the icon. In a button with no icon, it comes before the word.
- **Width**: The button keeps its width, so nothing beside it moves.
- **State**: The button is off while it works, and a screen reader says that it is busy. When the work ends, the button looks as before.
- **Count**: A number after the word stays and goes on counting, such as `Export HTML 3/10`.

A button that stops the work stays on. For example, you can click 'Cancel' while WAVE detects hosts.

These rules are for buttons only. The line of text beside a progress bar keeps its own text.

::: design
**REQ-5.2.1.20**

**Busy Buttons**: A button whose work takes time shows it the same way everywhere. It keeps its word, which never changes while it works (`Save` does not become a word for saving), so the user always sees what is being done. The button is disabled, is announced as busy to screen readers, and looks as before once the work ends.

| Button | Spinner |
|--------|---------|
| With an icon | Takes the place and the size of the icon |
| With no icon | Comes before the word with a 4-pixel gap, the two centered together: 10 pixels on a 32-pixel-high button, 12 pixels on a 40-pixel-high one |

The button keeps its width in both cases, so nothing beside it moves. A count that follows the word stays and goes on counting, such as `Export HTML 3/10`. A progress line beside a progress bar is not a button and keeps its own text. A button that stops the running work, such as Cancel while hosts are detected, stays clickable.
:::

## Skeletons

::: basics
While a list, a card or a table loads, you see plain shapes in its place. They have the form of the content that comes, so the page does not jump.

::: details
A skeleton shows the layout of the content before the content is there. It has these shapes:

| Shape | What it stands for |
|---|---|
| Lines | Text, labels and descriptions. |
| Circle | An icon or a status sign. |
| Rectangle | A card or another block of content. |
| Mix of these shapes | A part of the page with a layout of its own. |

The shapes follow the real content, so the page does not jump when the content takes their place:

- Lines of text have different widths, and the last one is often the shortest.
- The items of a list have the same space between them as the real items.
- A card shows a shape for each of its parts, such as the header and the buttons.

::: design
**REQ-5.2.1.20**

**Skeleton Component**: Skeletons render placeholder shapes that mirror the structure of content being loaded. Unlike spinners, skeletons preview the layout users will see once loading completes, reducing perceived wait time and preventing layout shift. This pattern applies to lists, cards, tables, and any content area where the structure is known before data arrives. Skeletons maintain layout stability and set expectations about incoming content.

**Skeleton Anatomy**: A skeleton placeholder consists of a rectangular or circular shape with a subtle shimmer animation. The base color uses a muted background tone, while the shimmer effect creates a highlight that travels across the shape from left to right. This movement indicates activity without demanding attention, allowing users to anticipate the content structure while understanding that loading is in progress.

**Skeleton Variants**: Four shape variants address common content patterns. Text skeletons represent text lines at varying widths to simulate paragraph structure. Circular skeletons serve as avatar and icon placeholders. Rectangular skeletons fill card bodies, images, and block content areas. Custom skeletons combine these primitives into composite loading states matching specific component layouts.

| Variant | Shape | Typical Height | Usage |
|---------|-------|----------------|-------|
| Text | Rounded rectangle | 14-16px | Text lines, labels, descriptions |
| Circular | Circle | Variable diameter | Avatars, icons, status indicators |
| Rectangular | Rounded rectangle | Variable | Cards, images, content blocks |
| Custom | Composite | Variable | Specific component layouts |

**Skeleton Visual Integration**: Skeleton placeholders derive their appearance from design system tokens.

| Element | Property | Token |
|---------|----------|-------|
| Base background | Color | `--color-bg-muted` |
| Shimmer highlight | Color | `--color-bg-subtle` |
| Border radius (text) | Radius | `rounded` (4px) |
| Border radius (card) | Radius | `rounded-lg` (8px) |
| Border radius (circular) | Radius | `rounded-full` |
| Shimmer animation | Duration | 1500ms |
| Shimmer animation | Timing function | `ease-in-out` |
| Shimmer animation | Iteration | Infinite |

**Shimmer Animation**: The shimmer effect creates a subtle wave of brightness traveling across the skeleton surface. A linear gradient with a semi-transparent highlight sweeps from left to right, spanning the full width of the skeleton. The highlight band occupies approximately 40% of the skeleton width at any moment, creating a smooth wave rather than an abrupt flash. This animation suggests loading activity while remaining unobtrusive.

**Composition Guidelines**: Skeleton layouts should accurately reflect the content they represent. Text skeletons should vary in width to simulate natural text line lengths, with the final line typically shorter than preceding lines. When representing lists, skeleton items should maintain consistent spacing matching the actual content grid. Card skeletons should include placeholder elements for all visible card sections, including headers, images, and action areas. This fidelity reduces visual jarring when real content replaces the skeleton.
:::

## Empty states

::: basics
An empty state is a short message in the place where data would be. You see it, for example, before you create your first Test, or when a search finds nothing.

::: details
In most cases, an empty state means that there is nothing here and that nothing went wrong. You meet it in these cases:

- You did not create anything in this part of WAVE yet, or you deleted all of it.
- A search or a filter finds nothing.
- The data could not load. The message then says so, and lets you try again.

It has up to four parts, from top to bottom:

| Part | What it tells you |
|---|---|
| Icon | What belongs here. It is a simple sign in a pale color, not a drawing. |
| Title | What the situation is. |
| Description | Why there is nothing, and what you can do. |
| Button | The next step. Some empty states have no button. |

The message stands in the middle of the area where the data would be. In a card, it stays inside the card. On a full page, it is in the middle of the main area. It never covers the navigation or a header.

::: design
**REQ-5.2.1.21** Empty state illustrations and guidance

Empty states communicate when a view contains no data to display, transforming potentially confusing blank screens into helpful guidance opportunities. These states appear when users first encounter a feature before creating content, after filtering or searching yields no results, or when data has been deleted or archived. Effective empty states reduce user confusion, provide clear direction for next steps, and maintain engagement during the onboarding experience.

**Component Anatomy**: An empty state consists of four hierarchical elements that work together to communicate context and guide action. The illustration provides immediate visual recognition that the empty condition is intentional rather than an error. The title states the current situation concisely in user-friendly language. The description elaborates on why the state is empty and what the user can do about it. The optional call-to-action button provides a direct path to populate the view with content.

**Visual Hierarchy**: The empty state centers vertically and horizontally within its container, drawing focus to the message without competing with surrounding interface elements. The illustration appears topmost, followed by the title, description, and action button in descending order. This arrangement guides the eye naturally from visual recognition through understanding to action.

**Contextual Placement**: Empty states occupy the content area where data would normally appear, inheriting the layout context of their container. In card-based layouts, the empty state appears within the card boundaries. In full-page views, the empty state centers in the main content region. The empty state should not overlap or displace navigation, headers, or other persistent interface elements, maintaining spatial consistency with the loaded state.

**Illustration Guidelines**: Empty state illustrations use simple, abstract iconography rather than detailed artwork. Icons from the Lucide library at the `icon-2xl` size (32px) serve as the primary visual element, rendered in muted colors to avoid overwhelming the message. The illustration should metaphorically represent the content type that would normally appear, helping users understand what belongs in the empty space. For example, a folder icon represents missing files, a list icon represents missing items, and a search icon represents no search results.

**Visual Integration**: Empty state components derive their appearance from the design system to maintain consistency across the application.

| Element | Property | Token |
|---------|----------|-------|
| Container | Padding | `space-8` (32px) |
| Container | Max width | 400px |
| Container | Text alignment | Center |
| Illustration | Size | `icon-2xl` (32px) |
| Illustration | Color | `--color-text-disabled` |
| Illustration | Margin bottom | `space-4` (16px) |
| Title | Font size | `text-lg` (18px) |
| Title | Font weight | `font-semibold` (600) |
| Title | Color | `--color-text-primary` |
| Title | Margin bottom | `space-2` (8px) |
| Description | Font size | `text-sm` (14px) |
| Description | Font weight | `font-normal` (400) |
| Description | Color | `--color-text-muted` |
| Description | Line height | 1.5 |
| Description | Margin bottom | `space-6` (24px) |
| Action button | Variant | Primary or Secondary |
| Action button | Size | Medium (40px height) |
:::

## What an empty state says

::: basics
The title names the situation, such as 'No tests yet'. The button takes you to the next step, such as a new Test or a list without filters.

::: details
The message depends on the reason why there is no data. This is what the list of Tests says, and [most other lists](../../guide/10-organize-tests/01-lists.md#empty-lists-and-errors) say the same about their own items:

| Reason | Title | Text | Button |
|---|---|---|---|
| You have no Tests yet | 'No tests yet' | What this place is for, and how to start. | 'Create Your First Test' |
| A search or a filter hides all Tests | 'No matching tests found' | Your filters match nothing, so change the search. | 'Clear Filters' |
| The Tests could not load | 'Unable to load tests' | What the problem is. | 'Try Again' |

A list whose items come from somewhere else has no button to create one.

::: design
**REQ-5.2.1.21**

**Empty State Variants**: Different contexts require tailored empty state messaging to provide relevant guidance.

| Context | Illustration | Title Example | Description Focus |
|---------|--------------|---------------|-------------------|
| First use | Feature-specific icon | "No tests yet" | Explain the feature's purpose and how to get started |
| No search results | Search icon | "No results found" | Suggest refining search terms or clearing filters |
| Filtered empty | Filter icon | "No matching items" | Explain active filters and offer to clear them |
| Deleted content | Trash icon | "Nothing here" | Confirm deletion context, offer undo if applicable |
| Error-induced empty | Alert icon | "Unable to load" | Explain the problem and provide retry option |

The list of tests has the titles 'No tests yet', 'No matching tests found' and 'Unable to load tests', with the buttons 'Create Your First Test', 'Clear Filters' and 'Try Again'. Most other lists use the same words for their own items. A list whose items come from somewhere else, such as Functions or Artifacts, has no button to create one.

::: details
The texts of all empty states follow the same rules:

- **Title**: It states the situation in a few plain words, in sentence case.
- **Description**: One or two sentences say why the place is empty and what to do next.
- **Tone**: The text encourages you and does not say sorry, because an empty place is a start and not a fault. Words such as 'Oops!' and 'Sorry!' do not show.
- **Button**: It goes to the next step at once, such as the window where you create a Test. Its label says what you get. Labels such as 'Get Started' and 'Continue' say too little.

::: design
**Content Guidelines**: Empty state copy should be concise, helpful, and action-oriented. Titles use sentence case and avoid technical jargon, stating the situation in three to five words. Descriptions expand on the title with one to two sentences explaining context and suggesting next steps. The tone remains encouraging rather than apologetic, treating the empty state as a starting point rather than a failure condition. Avoid phrases like "Oops!" or "Sorry!" that imply system fault when the state is normal.

**Action Button Behavior**: When an empty state includes a call-to-action, the button should lead directly to the most logical next step. For first-use empty states, this typically opens a creation flow or wizard. For no-results states, the button might clear filters or broaden search scope. The button label uses active verbs describing the outcome, such as "Create Test" or "Clear Filters" rather than vague labels like "Get Started" or "Continue."
:::

## When the content arrives

::: basics
The content takes the place of the skeleton or of the empty state. When WAVE cannot load the content, you see an error.

::: details
The content takes the place of the skeleton or of the empty state as soon as it is there.

A skeleton never stays forever. When the data does not load, an error takes its place. [Errors and confirmations](03-errors-and-confirmations.md#when-data-does-not-load) tells which one.

::: design
**REQ-5.2.1.20**

**Loading State Transitions**: When content loads successfully, skeletons should transition smoothly to the real content. The skeleton fades out while the actual content fades in simultaneously over 150 milliseconds. This crossfade prevents abrupt visual changes and maintains the sense of continuous interface behavior. If loading fails, the skeleton should transition to an appropriate error state rather than remaining indefinitely.

**REQ-5.2.1.21**

**Transition Behavior**: When content becomes available, the empty state transitions smoothly to the content view. The empty state fades out while the content fades in over 200 milliseconds, preventing jarring visual changes.
:::

## Reduced motion

::: basics
When you prefer less motion on your screen, a spinner stands still.

::: details
When your system is set to [reduce motion](../03-design-system/02-type-spacing-and-motion.md#turn-motion-off), spinners and skeletons stand still. A skeleton then shows only its plain color. The place and the form of both still tell you that something loads.

::: design
**REQ-5.2.1.20**

**Reduced Motion Support**: When users prefer reduced motion, loading indicators adapt to respect this preference. Spinners stand still. Skeleton shimmer animations pause entirely, displaying the static placeholder color without movement. The static state still communicates loading through context and position, maintaining functional feedback without motion that may cause discomfort.
:::
