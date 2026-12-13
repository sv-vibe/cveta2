# Partition full fetch by the latest completed result per image

Several CVAT tasks can annotate or delete the same frame. Use completion and image history to produce separate current, obsolete, in-progress and deleted tables, retaining enough evidence to distinguish pending deletions and reopened images.

`fetch` applies project and ignore selection, emits the four partitions and a dataset draft, and can retain raw and per-task tables or filter completed tasks. `fetch-task` selects explicit tasks and emits dataset and deletion tables. Extraction preserves empty frames, rectangles, convertible polygons and review issues. `ignore` maintains exclusions and `whats-new` compares completed tasks to a local baseline, including relevant sibling tables. [Fetch orchestration](../../cveta2/application/use_cases/fetch.py) · [Partition rules](../../cveta2/domain/partition.py) · [Baseline](../../cveta2/application/use_cases/whats_new.py) · [Partition cases](../../tests/test_partition.py) · [Fetch interfaces](../../tests/test_api_fetch.py) · [Ignore handling](../../tests/test_ignore_command.py)

Full fetch and managed init/update promote by default. A nonignored task qualifies only when every job of any type is completed at annotation or acceptance and at least one needs promotion. Strict cache invalidation precedes the first job change. A later write failure can leave earlier jobs promoted. `--no-skip-validation` or `skip_validation=False` disables promotion. Task fetch reads the selected tasks directly. [Promotion preconditions](../../cveta2/application/use_cases/promotion.py) · [Default and opt-out](../../tests/test_fetch_skip_validation.py) · [Managed ordering](../../tests/managed/test_promotion_order.py) · [Task fetch](../../tests/test_fetch_task.py)

[Completion evidence](../../cveta2/domain/completion.py) distinguishes typed fetch rows
from lexical bundle cells. Each uses the historical acceptance and completed job fields
only when the explicit task flag is missing. Baseline discovery still needs explicit evidence.
