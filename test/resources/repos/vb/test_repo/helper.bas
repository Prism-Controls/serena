Attribute VB_Name = "Helper"
Option Explicit

' Helper utility functions

Public Function CalculateSum(ByVal a As Long, ByVal b As Long) As Long
    CalculateSum = a + b
End Function

Public Function IsValidAge(ByVal age As Integer) As Boolean
    IsValidAge = (age > 0 And age < 150)
End Function

Public Sub LogMessage(ByVal msg As String)
    Debug.Print "[LOG] " & msg
End Sub

Public Function FormatName(ByVal firstName As String, ByVal lastName As String) As String
    FormatName = lastName & ", " & firstName
End Function
