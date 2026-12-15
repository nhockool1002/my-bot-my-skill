# uTest test case page automation (platform.utest.com)

## Read
- `get_page_text` on `/testcycles/<c>/testcases/<t>` → steps, expected results, current status/comments/attachments.
- Messages/IR: `/testcycles/<c>/testcases/<t>/discussion`.

## Attach
- `find` with query `type="file"` → per step there is a hidden and a visible `file-input`; use the **visible / "in <existing attachment name>"** ref of that step (order = Step 1..N). Upload with `file_upload` (≤ 10 MB per call; split large sets).
- Works in Info Requested state too (no Undo needed).

## Pass / Fail
- `find` "Pass Step N" → click the ref (or `document.querySelector('button.pass[aria-label^="Pass Step N"]').click()`). Selected state label becomes "Pass Step N, Selected".
- Clicking Pass may open the "Step Passed" comment modal directly.

## Comment
1. Click the step's "Add / Edit Comment" link (find → ref) → modal "Step Passed/Failed" with a textarea.
2. `javascript_tool`: `const ta=document.querySelector('.modal textarea'); ta.focus(); ta.select();`
3. `computer type` the text (native value setter is hooked by a logger script and throws "Illegal invocation"; `form_input` sets the value but it is NOT saved).
4. Click **Finished** (green, bottom-right of modal).

## Verify (always)
`location.reload()` then:
```js
const t=document.body.innerText;
[[...document.querySelectorAll('button.pass')].map(b=>b.getAttribute('aria-label')),
 t.includes('<first words of each comment>'),
 (t.match(/StepN_/g)||[]).length]
```
Do not click "Submit Results", "Undo Submission", or "Confirm all requested info is added".
