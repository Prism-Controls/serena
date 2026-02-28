#COMPILE EXE
#DIM ALL

' Type definition for item data
TYPE ItemInfo
    ItemName AS STRING * 64
    Quantity AS LONG
    Price    AS DOUBLE
END TYPE

' Union for value conversion
UNION ValueUnion
    lVal AS LONG
    sVal AS SINGLE
END UNION

' Macro for debug output
MACRO DebugPrint(text) = #IF %DEF(%DEBUG): PRINT text: #ENDIF

SUB ProcessItem(item AS ItemInfo)
    LOCAL total AS DOUBLE
    total = item.Quantity * item.Price
    PRINT item.ItemName; " - Total: "; FORMAT$(total, "#.##")
END SUB

FUNCTION CalculateTotal(items() AS ItemInfo, count AS LONG) AS DOUBLE
    LOCAL i AS LONG
    LOCAL total AS DOUBLE
    FOR i = 0 TO count - 1
        total = total + (items(i).Quantity * items(i).Price)
    NEXT i
    FUNCTION = total
END FUNCTION

FUNCTION FormatCurrency(value AS DOUBLE) AS STRING
    FUNCTION = "$" & FORMAT$(value, "#,###.00")
END FUNCTION

SUB PrintReport(title AS STRING, total AS DOUBLE)
    PRINT title
    PRINT STRING$(40, "-")
    PRINT "Grand Total: "; FormatCurrency(total)
END SUB

FUNCTION PBMAIN() AS LONG
    DIM items(1) AS ItemInfo
    items(0).ItemName = "Widget"
    items(0).Quantity = 10
    items(0).Price = 5.99
    items(1).ItemName = "Gadget"
    items(1).Quantity = 5
    items(1).Price = 12.50
    ProcessItem items(0)
    ProcessItem items(1)
    PrintReport "Inventory Report", CalculateTotal(items(), 2)
    FUNCTION = 0
END FUNCTION
