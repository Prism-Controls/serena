' Helper include file for shared utility functions

FUNCTION StringRepeat(text AS STRING, count AS LONG) AS STRING
    LOCAL i AS LONG
    LOCAL result AS STRING
    FOR i = 1 TO count
        result = result & text
    NEXT i
    FUNCTION = result
END FUNCTION

FUNCTION IsPositive(value AS LONG) AS LONG
    FUNCTION = (value > 0)
END FUNCTION

SUB LogMessage(msg AS STRING)
    PRINT "[LOG] "; msg
END SUB

FUNCTION MaxValue(a AS LONG, b AS LONG) AS LONG
    IF a > b THEN
        FUNCTION = a
    ELSE
        FUNCTION = b
    END IF
END FUNCTION
