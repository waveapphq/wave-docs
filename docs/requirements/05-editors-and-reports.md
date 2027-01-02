# 3.6 and 3.7 Editors and reports

This page tells what WAVE must do. The [Guide](../guide/01-what-is-wave.md) and the [Blocks](../blocks/01-about-blocks.md) tell what it does today.

## Edit JSON, YAML and XML

::: basics
WAVE must let you edit JSON, YAML and XML. The editor checks the text for errors, gives it a clean layout, and turns YAML into JSON or JSON into YAML.

::: details
One editor in WAVE does this work for all three formats:

- **Check**: It checks the syntax of JSON and YAML. For XML, it checks that the text is well formed.
- **Layout**: It gives JSON, YAML and XML a clean indentation.
- **Conversion**: It turns YAML into JSON, and JSON into YAML.

To use the editor, see [Values in a Block](../guide/05-workbench/06-values-in-a-block.md#edit-a-long-text).

::: design
- REQ-3.6.2.1: YAML syntax validation
- REQ-3.6.2.2: JSON syntax validation
- REQ-3.6.2.3: JSON Schema validation for JSON files
- REQ-3.6.2.4: XML editor with XSD validation support
- REQ-3.6.2.5: XSD loading and referencing in XML editor
- REQ-3.6.2.6: Format conversion (JSON↔YAML)
- REQ-3.6.2.7: Diff view for comparing versions
- REQ-3.6.2.8: JSON formatter/beautifier (indent, sort keys)
- REQ-3.6.2.9: YAML formatter (proper indentation, alignment)
- REQ-3.6.2.10: XML formatter (indent, attribute formatting)
:::

::: design
## Edit Logstash pipelines

- REQ-3.6.1.1: Basic text editor with monospace font
- REQ-3.6.1.2: Syntax validation on save (via Logstash config test)
- REQ-3.6.1.3: Display validation errors below editor
:::

## Save files with a run

::: basics
WAVE must be able to make artifacts of a run in JSON. You must be able to choose the folder that holds them.

::: details
To find and download these files, see [Artifacts](../guide/11-results/03-artifacts.md). To choose the folder, see [Where the files are](../guide/11-results/03-artifacts.md#where-the-files-are).

::: details design
- REQ-3.7.1.1: JSON artifact generation
- REQ-3.7.1.3: Artifact compression
- REQ-3.7.1.4: Store artifacts in configurable temp folder
:::

## Read a report

::: basics
WAVE must make a report of a run as an HTML page. The report shows what passed and what failed, when each part ran, the errors, and the log.

::: details
| To learn about | Read |
|---|---|
| What a report shows, and the filter for its log | [Reports](../guide/11-results/02-reports.md) |
| Writing your own lines to the log | [Log](../blocks/06-system/04-log.md) |
| The levels of a line, from DEBUG to FATAL | [Console](../guide/09-run-and-debug/07-console.md) |

In this list, framework logs are the lines that WAVE writes itself. The report shows them together with your own.

::: details design
- REQ-3.7.2.1: HTML report generation
- REQ-3.7.2.2: Pass/fail summary
- REQ-3.7.2.3: Execution timeline
- REQ-3.7.2.4: Error details with context
- REQ-3.7.2.5: Custom logging from tests/blocks
- REQ-3.7.2.6: Log levels (DEBUG, INFO, WARN, ERROR, FATAL)
- REQ-3.7.2.7: Merge custom and framework logs in reports
- REQ-3.7.2.8: Filter logs by level in report viewer
- REQ-3.7.2.9: Log level inheritance (test→suite→regression)
:::

## Know who ran a Test

::: basics
WAVE must save who started a run, and show it in the report.

::: details
To see where a report shows this, read [Reports](../guide/11-results/02-reports.md#read-the-summary).

::: details design
- REQ-3.7.3.1: Extract user from git config
- REQ-3.7.3.2: Prompt for name if not available
- REQ-3.7.3.3: Store user in artifacts
- REQ-3.7.3.4: Display user in reports
:::
