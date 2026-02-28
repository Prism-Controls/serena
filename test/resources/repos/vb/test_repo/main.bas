Attribute VB_Name = "Main"
Option Explicit

' Type definition for user data
Type UserInfo
    Name As String
    Age As Integer
    Active As Boolean
End Type

' Module-level variables
Private mUserCount As Long

' Enum for status codes
Enum StatusCode
    StatusOK = 0
    StatusError = 1
    StatusNotFound = 2
End Enum

Public Sub ProcessUser(ByVal userName As String, ByVal userAge As Integer)
    Dim user As UserInfo
    user.Name = userName
    user.Age = userAge
    user.Active = True
    mUserCount = mUserCount + 1
    DisplayMessage FormatUserInfo(user)
End Sub

Public Function FormatUserInfo(ByRef user As UserInfo) As String
    FormatUserInfo = "Name: " & user.Name & ", Age: " & CStr(user.Age)
End Function

Public Function GetUserCount() As Long
    GetUserCount = mUserCount
End Function

Private Sub DisplayMessage(ByVal msg As String)
    Debug.Print msg
End Sub

Public Sub Main()
    ProcessUser "Alice", 30
    ProcessUser "Bob", 25
    DisplayMessage "Total users: " & CStr(GetUserCount())
End Sub
