# ROGII | Help Resources

Source: https://kb.solo.cloud/Logs+Printing

Hard copy logs can be printed from any printer that accepts continuous feed fanfold paper from TLog, either by printing directly to a printer or by first creating a PDF file and then printing the PDF to a printer.

### Printing Logs Directly to a Plotter

First, select PRINTER SETUP in the menu in order to set the paper size and paper source and select the appropriate margins. For instance, the minimum left and right margins that the iSys plotters support is 0.13 inches. (See Figure 19 below.)

The orientation for this particular plotter is set for Portrait, and the source in this case is configured for Automatically Select. Once the settings are configured, select OK to save them.

![Page Setup.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118309983/Page%20Setup.png?version=1&modificationDate=1778070807910&cacheVersion=1&api=v2&width=272&height=323)

Select *FILE -> PRINT* from the menu bar in TLog to print logs to a continuous feed plotter. Make sure the Zoom Level is set to the appropriate scale (i.e. 5” = 100’) and select the *CHOOSE HEADERS TO PRINT* button to select the appropriate headers to include in the log. Make sure that PRINTER is selected and then select the Depth Range from the bottom of the same menu. The options are to *Print All Data, Print Recent Depth* and *Print Depth Range*. Then select OK to open the Print menu. Make sure that the default printer is set correctly, from the drop-down menu. Known continuous feed high quality plotters that are currently supported in native format are the iSys iTerra Elite and the iSys iTerra TL1290.

Select the PROPERTIES button from the PRINT menu to make sure the appropriate Paper Size, Paper Type and other printer parameters are set properly. The *Paper Size* would normally be set to indicate a continuous feed or fan-fold paper and the orientation for vertical logs should be set to Portrait. Once the printer parameters are configured properly, just select *OK* to print the output to the printer.

### Printing PDF Files to a Plotter

If there are any problems printing to a particular printer, another option is to export the output to a PDF file and then use Adobe Acrobat Reader (<http://get.adobe.com/reader/> ) to print the PDF file to the plotter.

To create a PDF file, just select FILE PRINT and then select PDF from the menu. Then select the appropriate Zoom Level and Depth Range to print from the menu. Select SAVE PDF and TLog will request a file name for the PDF image. Insert a file name and then select SAVE. TLog will then create a PDF image and then open it in Adobe Acrobat Reader to review it.

![PrintAERHeaders_Highlights.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118309983/PrintAERHeaders_Highlights.png?version=1&modificationDate=1778070807935&cacheVersion=1&api=v2&width=413&height=506)

In order to print the PDF file from *Adobe Acrobat Reader* to a continuous feed printer, just select *FILE -> PRINT* from the Adobe Acrobat Reader menu, then select the appropriate *Printer Name* from the drop down menu, and **be sure to change the Page Scaling to NONE** to eliminate page breaks in the printout.

Be sure to select the appropriate Printer Settings first, by selecting the PROPERTIES button next to the printer name. Settings in PROPERTIES will include paper size, which is usually set to 8.5” x 11” for standard log sizes. Also be sure to set the quality of the output, usually set to 600x600 dpi for many high quality printers.

For vertical logs, the Orientation should be set to *Portrait*, while horizontal logs should be set to *Landscape* mode. Once all of the appropriate printer setup choices have been designated, select *OK* to go back to the *Adobe Acrobat Print* menu and select *OK* to print

### Selecting and Editing Headers

TLog supports AER or SPWLA Header attributes. Navigate to the “Headers” menu and activate the Header type. The activated Header type will display a checkmark next to it.

![Edit-Header-AER-Menu.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118309983/Edit-Header-AER-Menu.png?version=1&modificationDate=1778070807959&cacheVersion=1&api=v2&width=227&height=94)

To edit and enter Header information, select “Edit Headers…” or Ctrl+Shift+H.

![Edit-Header-AER-EditHeaders.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118309983/Edit-Header-AER-EditHeaders.png?version=1&modificationDate=1778070807974&cacheVersion=1&api=v2&width=227&height=94)

In this window, enter Header information in the available fields to populate for printing and exporting.

![Edit-AER-EditScreen.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6118309983/Edit-AER-EditScreen.png?version=1&modificationDate=1778070807990&cacheVersion=1&api=v2&width=398&height=455)

### Creating Tiff and PNG Image Files

TLog can create both TIFF and PNG files, in addition to PDFs, for digital archival of mudlog data. In order to create a TIFF or PNG file, first be sure that all necessary header information for the well has been inserted into the header by selecting *HEADERS -> EDIT HEADERS.*

Once all necessary header information has been populated, then select *FILE -> EXPORT -> WELL DATA* to bring up the *PRINT/EXPORT* menu. Then just select either *IMAGE (PNG)* or *IMAGE (TIFF)* in the OUTPUT section. Then select *GRAYSCALE* and/or *COMPRESSED* if desired. Then select the appropriate *DEPTH RANGE* to save and then select *EXPORT* to create the file. A menu will appear requesting the name of the file and a folder where to save the file to. Once this information is entered, then select *SAVE*.

### Previewing Logs using Print Preview

*PRINT PREVIEW* may be used at any time to preview the current log before printing, which will include any headers, logos and horizontal well profiles, such as Survey Plan or Survey Elevation. Just select *NEXT* (or *PREVIOUS*) to view the entire well when the log appears in *PRINT PREVIEW*.