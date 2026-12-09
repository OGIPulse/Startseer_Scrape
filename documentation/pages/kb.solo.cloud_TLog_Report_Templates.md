# ROGII | Help Resources

Source: https://kb.solo.cloud/TLog+Report+Templates

[TLog](/TLog)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

TLog Report Templates

Report Templates in TLog 26.4 let users create reusable, branded report layouts that can be edited, saved, shared within a company, and exported to PDF. The feature is designed to reduce repeat setup work while keeping report content flexible for each job.

Use Report Templates when you need a structured report with editable Header and Footer sections, company branding such as logos, auto-filled well information from Solo, and a repeatable layout that can be reused by other users in the same company.

# What the feature does

The Report Templates feature adds a configurable report format inside TLog. Instead of building report content from scratch each time, users can start from a template, edit the visible fields in a table-style layout, and save that layout as a reusable preset.

* Header and Footer sections are editable.
* Logos and section images can be uploaded into the report.
* Attribute fields are editable directly in the report layout.
* Well Data and Partners are populated automatically from the linked well in Solo where data is available.
* Entered values and uploaded files remain saved after the report is saved.
* Completed reports can be exported to PDF.
* Saved presets can be reused by other users in the same company.

# How Report Templates work

A report is made up of editable sections that combine manually entered content and automatically populated well information.

| Area | Purpose | How it is filled |
| --- | --- | --- |
| Header | Top section for branding, title, and key report identifiers | Manually edited, with support for uploaded logos and editable fields |
| Body fields | Main report attributes shown in a table layout | Manually edited by the user |
| Well Data | Core well information | Auto-populated from the linked Solo well where possible |
| Partners | Partner and related well-party information | Auto-populated from the linked Solo well where possible |
| Footer | Bottom section for notes, signoff content, or secondary branding | Manually edited |

Auto-population depends on the linked well in Solo and on the required data being available there. If a value is not available in Solo, enter it manually in the report.

# How to create and edit a report

1. In TLog, open the log you want to report on.
2. Open the reporting header or footer editor from the main toolbar by clicking **Reporting Header** or **Reporting Footer**. In TLog 26.4, the report template controls are part of the reporting header/footer view.

   ![image-20260912-220137.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6512148529/image-20260912-220137.png?version=1&modificationDate=1789250499269&cacheVersion=1&api=v2&width=464&height=42)
3. The report preview opens with the report toolbar at the top. Use the layout selector, such as **Composite Log**, to choose the report layout to work from.

   ![image-20260912-220250.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6512148529/image-20260912-220250.png?version=1&modificationDate=1789250573418&cacheVersion=1&api=v2&width=611&height=304)
4. Edit the visible report sections directly in the preview. For example, update the title, scale, Well Data, Partners/Contractors/Geologists, DDR, Wellbore Data, LWD Summary, Well Structure, and other editable table fields as needed.
5. Use the image placeholders to add logos, a location map, well structure image, or other section images where required.
6. Use **Tables** to add or manage report tables, and use the zoom controls to review the layout while editing.
7. Review the Well Data and Partners sections and confirm any values populated from Solo. If a value is missing or incorrect, enter or correct it manually.
8. Save the report so the entered data and uploaded images are retained.
9. Click **Export** in the report toolbar when the report is ready to generate the PDF.

# Editing report content

Most visible report fields are designed to be directly editable, which makes the template suitable for both standardized and one-off reports.

* Use the Header for report identity, branding, and summary details.
* Use the Footer for notes, disclaimers, contact information, or approval text.
* Edit attribute values directly in the table layout to match the reporting need.
* Use uploaded images for logos or section visuals where appropriate.

Best practice: create one clean company-standard preset first, then make job-specific copies only when the report structure truly needs to differ.

## **Renaming the Report Title**

*New in TLog 2026.6.0.* The title line at the top of the report header reads "Composite Log" by default. You can rename it for each project.

1. Open the report from **Reporting Header** or **Reporting Footer**.
2. Double-click the title in the report header. You can type straight away.
3. Type the new title, up to 26 characters. Titles longer than 20 characters are drawn a little smaller so they stay on one line.
4. Press **Enter** or click outside the title to keep it. Press **Esc** to cancel.

![image-20261116-201242.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6512148529/image-20261116-201242.png?version=1&modificationDate=1794859963706&cacheVersion=1&api=v2&width=715&height=174)

The title is saved with the project. It appears on both report panels and in the exported PDF.

**Note:** the report title and the layout name are separate. Renaming the title does not rename the layout in the Layout list.

# Using auto-populated Solo data

TLog can fill parts of the report automatically from the well linked in Solo. This reduces duplicate data entry and helps keep report details aligned across systems.

* The Well Data section is filled from the linked well where matching data exists.
* The Partners section is also filled from the linked well where matching data exists.
* Users should still review the populated values before final export.

> Auto-populated data improves speed and consistency, but it should still be treated as report input that needs a final user check before issue or distribution.

# Saving reports and presets

There are two different save concepts in this feature: saving the report content itself, and saving a reusable preset.

| Save type | What it saves | Typical use |
| --- | --- | --- |
| Report save | Entered field values and uploaded files for that report | Continue editing later without losing content |
| Preset save | The reusable report layout and structure | Apply the same format across future reports |

When a preset is saved, it becomes available to any user in the same company. This supports standardization across teams and reduces repeated layout setup.

Because presets are shared company-wide, use clear naming and avoid overwriting a broadly used layout unless the change has been agreed internally.

# Saving and sharing a custom report layout

Use a Company Preset when the report layout should be reusable by other TLog users in the same company. This is intended for standardized report headers, footers, branding, table structure, and commonly used section layouts.

1. Open the report area from the main TLog toolbar by selecting **Reporting Header** or **Reporting Footer**.
2. Choose the layout you want to start from, then edit the report fields, tables, logos, and section images as needed.
3. Save the report template by using the adding button

   ![image-20260912-220953.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6512148529/image-20260912-220953.png?version=1&modificationDate=1789250995620&cacheVersion=1&api=v2&width=611&height=35)
4. To reuse an available company preset later, reopen **Reporting Header** or **Reporting Footer** and select the preset from the layout list if it appears there.

If a preset does not appear for another user, confirm that both users are signed in under the same Solo company/organization. If there is no visible company preset/publish control in the report editor, do not document one as an available user action until the exact UI control is confirmed for that TLog build.

Company presets are shared. Before replacing or updating an existing company preset, confirm that the change should apply to everyone who uses that preset.

# Exporting to PDF

After the report content is complete and reviewed, the report can be exported to PDF for sharing, printing, or formal delivery.

* Confirm the branding, images, and field values before export.
* Check that auto-populated Solo data is correct.
* Verify the Header and Footer formatting.
* Export the completed report to PDF.