# ROGII | Help Resources

Source: https://kb.solo.cloud/Template

The Template Configurator in Solo Feed Input allows you to create, manage, and apply standardized curve list templates for streaming logs into StarSteer. Templates let you rename and select curves for streaming quickly and consistently, eliminating the need to manually configure each well.

## Overview

A **template** is a reusable configuration of curve renaming and selection rules for streaming. Instead of manually picking and renaming curves every time you switch wells, you can apply a template to automatically match, rename, and select the right curves.

There are three types of templates:

* **ROGII Template** — A pre-built, system-provided template containing standard mnemonic groupings for the most common geosteering curves. This template cannot be edited or deleted by any user.
* **Private Templates** — Personal templates visible only to the user who created them. Tied to the global project.
* **Public Templates** — Templates shared with all users across the global project and its virtual projects. The owner can lock a public template to prevent others from editing it.

## Creating a Template

You can create a new template in several ways:

1. **From scratch** — Open the Template Configurator and create an empty template from the drop down menu of template list, then add curves manually (a) or via drag-and-drop from the SS Logs tab (b).

![image-20260611-171252.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-171252.png?version=1&modificationDate=1781197973586&cacheVersion=1&api=v2&width=657&height=341)![image-20260611-172340.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-172340.png?version=1&modificationDate=1781198622931&cacheVersion=1&api=v2&width=647&height=100)

2. **By cloning** — Duplicate an existing public or your own private template. The cloned template is named `<Original Name> duplicate 1`.

![image-20260611-170842.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-170842.png?version=1&modificationDate=1781197723381&cacheVersion=1&api=v2&width=661&height=131)

3. **From selected curves** — Select curves in a source (or multiple sources) and create a template based on that selection.

![image-20260611-172812.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-172812.png?version=1&modificationDate=1781198894379&cacheVersion=1&api=v2&width=709&height=323)

4. **By drag-and-drop** — Drag individual curves or an entire log folder into the Template Configurator.

New templates are always created as **Private** by default. The auto-generated name follows the pattern `Template 1`, `Template 2`, etc.

**Note:** Offsets and StarSteer folder assignments are **not** saved in templates. Templates only store curve renaming and grouping information.

## Template Structure: Blocks

Each template is made up of **blocks**. A block groups related mnemonics together:

* **Target Mnemonic** — The name the curve will be renamed to when the template is applied (the block name).
* **Original Mnemonics** — A list of source curve names that should be matched and renamed to the Target Mnemonic.

When you add the first curve to a block, its name automatically becomes the block's Target Mnemonic. You can rename the block at any time.

### Working with Blocks

* **Add mnemonics** to a block by typing them manually or dragging curves from the SS Logs tab.
* **Remove or move mnemonics** between blocks as needed.
* **Delete a block** — Empty blocks are preserved in the template and are not auto-deleted. You can delete them manually.
* All changes are saved automatically.

![image-20260611-173946.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-173946.png?version=1&modificationDate=1781199588877&cacheVersion=1&api=v2&width=327&height=362)

![image-20260611-174928.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-174928.png?version=1&modificationDate=1781200169345&cacheVersion=1&api=v2&width=327&height=50)

![image-20260611-174509.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-174509.png?version=1&modificationDate=1781199910889&cacheVersion=1&api=v2&width=327&height=71)

## Editing a Template

* The template **owner** can always edit their own templates (both private and public).
* Other users can edit a **public unlocked** template.

![image-20260611-175907.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-175907.png?version=1&modificationDate=1781200749271&cacheVersion=1&api=v2&width=665&height=139)

* **Public locked** templates can only be edited by the owner.

![image-20260611-180050.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-180050.png?version=1&modificationDate=1781200851777&cacheVersion=1&api=v2&width=657&height=137)

* The **ROGII template** cannot be edited by anyone.

When editing a template:

* You can rename the template, add/remove/edit blocks, and rearrange mnemonics.

![image-20260611-180214.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-180214.png?version=1&modificationDate=1781200935875&cacheVersion=1&api=v2&width=656&height=286)

Editing a template **does not affect** any curves, wells, or streaming where the template was previously applied.

## Applying a Template

To apply a template, streaming must be **stopped** in StarSteer. You need at least a **Geotech** role on the project.

### How it works:

1. In Template Configurator: choose a template from the list. You can preview its contents before applying.
2. Hit “Apply“ and select the source(s) or log folder(s) you want to apply the template to.

![image-20260611-183225.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-183225.png?version=1&modificationDate=1781202747992&cacheVersion=1&api=v2&width=581&height=175)

2. The system matches curves in the selected source/folder against the template's Original Mnemonics.
3. Matched curves are:

   * **Renamed** to the corresponding Target Mnemonic.
   * **Selected for streaming**.
4. Curves that don't match any block in the template are left unchanged and unselected.
5. Hit “Confirm“ to apply selected template.

### Important rules:

* **Offsets and StarSteer folders** are not changed by template application.
* You'll see a notification:

  + ✅ *"Template applied"* — All curves matched successfully.
  + ⚠️ *"Template partially applied"* — Some curves matched; review and manually configure the rest.
  + ❌ *"Failed to apply template"* — No curves matched the source data structure.
* Templates are applied as a **one-time action**. If a new log folder/curve would be created later, the template are not automatically processed — you must re-apply the template.
* You can always reset to original default.

![image-20260611-202929.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-202929.png?version=1&modificationDate=1781209770917&cacheVersion=1&api=v2&width=709&height=234)

## Renaming Individual Curves

You can also rename curves one at a time without using a template:

1. Select a curve in the source list, select the rename icon.

![image-20260611-211251.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-211251.png?version=1&modificationDate=1781212372932&cacheVersion=1&api=v2&width=709&height=119)

2. Enter a new name manually.
3. The original mnemonic is always displayed alongside the custom name.

![image-20260611-211425.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-211425.png?version=1&modificationDate=1781212466894&cacheVersion=1&api=v2&width=709&height=107)

Renaming rules:

* Allowed characters: letters, digits, spaces, hyphens, underscores, periods, commas.
* Maximum length: 255 characters.
* Renaming does not affect offsets, StarSteer folders, or checkbox state.
* Renaming is only available when streaming is stopped.

When you rename curves in a virtual project, the changes apply to the well across all projects where that well is used.

### Resetting Curve Names

You can reset renamed curves back to their **original source names**:

* **Single curve** — Reset one curve at a time.

![image-20260611-211640.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-211640.png?version=1&modificationDate=1781212602122&cacheVersion=1&api=v2&width=709&height=102)

* **All curves in a well** — Reset all renamings at once.

![image-20260611-211607.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-211607.png?version=1&modificationDate=1781212568479&cacheVersion=1&api=v2&width=550&height=93)

“**Reset to default**” always go back to the original mnemonic. Intermediate names from previous template applications are not preserved.

## Sharing Templates Across Projects

You can share your own templates (private or public) with other global projects:

1. Open the template's sharing settings: go to “Share” button in Template Configurator
2. Select the global or virtual project(s) where you want the template to be available.
3. Hit “Confirm” to apply.
4. The template becomes accessible in the selected project and all its virtual projects.

![image-20260611-212316.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-212316.png?version=1&modificationDate=1781212997861&cacheVersion=1&api=v2&width=658&height=505)

Key points:

* The shared template is the **same template** (not a copy) — any edits are reflected across other projects.
* Privacy and lock settings are preserved.
* Only the template **owner** can share or stop sharing.
* A template must always remain available in at least one project.

## Deleting a Template

* **Private templates** can only be deleted by the owner.
* **Public templates** can only be deleted by the owner (or a company admin for locked templates).
* The **ROGII template** cannot be deleted.
* Deleting a template **does not affect** any previously renamed curves or streaming configurations.
* A confirmation prompt is shown before deletion.

![image-20260611-212559.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6236700680/image-20260611-212559.png?version=1&modificationDate=1781213160820&cacheVersion=1&api=v2&width=666&height=282)