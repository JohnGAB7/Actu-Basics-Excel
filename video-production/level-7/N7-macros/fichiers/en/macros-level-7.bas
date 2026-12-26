Attribute VB_Name = "Module1"
' Actu-Basics Excel, Level 7 "Macros": the procedures from the video (fictional data).
' One procedure per name in a module: import this file, then run each macro with F5 or F8.

Sub FormatHeaders()
    Range("A1:C1").Select
    Selection.Font.Bold = True
    Columns("A:C").EntireColumn.AutoFit
End Sub

Sub Check()
    Range("D2").Select
    ActiveCell.FormulaR1C1 = "Checked"
End Sub

Sub CheckHere()
    ActiveCell.FormulaR1C1 = "Checked"
    ActiveCell.Offset(1, 0).Range("A1").Select
End Sub

Sub NextRow()
    ActiveCell.Offset(1, -3).Range("A1").Select
End Sub

Sub Title()
    ' Sheet title
    Range("A1").Value = "Policies 2026"
    Range("A1").Font.Bold = True
    Range("A1").Font.Size = 14
End Sub

Sub FormatHeaders2()
    ' Bold headers, autofit columns
    Range("A1:C1").Font.Bold = True
    Columns("A:C").AutoFit
End Sub

Sub Commission1()
    Cells(2, 4).Value = Cells(2, 3).Value * 0.1
End Sub

Sub TotalNorth()
    Dim total As Double
    total = Range("C2").Value + Range("C5").Value
    MsgBox "North premiums: " & total
End Sub

Sub TotalPremiums()
    Dim total As Double
    total = WorksheetFunction.Sum(Range("C2:C6"))
    Range("C7").Value = total
    Range("A7").Value = "Total"
End Sub

Sub Commissions()
    Dim i As Long
    For i = 2 To 6
        Cells(i, 4).Value = Cells(i, 3).Value * 0.1
    Next i
End Sub

Sub Commissions2()
    Dim i As Long
    For i = 2 To 6
        If Cells(i, 3).Value >= 1500 Then
            Cells(i, 4).Value = Cells(i, 3).Value * 0.12
        Else
            Cells(i, 4).Value = Cells(i, 3).Value * 0.1
        End If
    Next i
End Sub

Sub Commissions3()
    Dim i As Long, lastRow As Long
    lastRow = Cells(Rows.Count, 1).End(xlUp).Row
    For i = 2 To lastRow
        If Cells(i, 3).Value >= 1500 Then
            Cells(i, 4).Value = Cells(i, 3).Value * 0.12
        Else
            Cells(i, 4).Value = Cells(i, 3).Value * 0.1
        End If
    Next i
End Sub

Sub ClearAll()
    Range("D2:D7").ClearContents
End Sub

Sub TotalSouth()
    Dim total As Double
    total = Cells(3, 3).Value + Cells(6, 3).Value
    Range("C8").Value = total
    MsgBox "South premiums: " & total
End Sub

Sub Classify()
    Dim i As Long, lastRow As Long
    lastRow = Cells(Rows.Count, 1).End(xlUp).Row
    For i = 2 To lastRow
        If Cells(i, 3).Value >= 1500 Then
            Cells(i, 4).Value = "Large"
        Else
            Cells(i, 4).Value = "Small"
        End If
    Next i
End Sub

Sub MonthlyReport()
    Dim i As Long, lastRow As Long, total As Double
    Range("A1:D1").Font.Bold = True
    lastRow = Cells(Rows.Count, 1).End(xlUp).Row
    For i = 2 To lastRow
        If Cells(i, 3).Value >= 1500 Then
            Cells(i, 4).Value = Cells(i, 3).Value * 0.12
        Else
            Cells(i, 4).Value = Cells(i, 3).Value * 0.1
        End If
    Next i
    total = WorksheetFunction.Sum(Range("D2:D" & lastRow))
    MsgBox "Commissions: " & total
End Sub
