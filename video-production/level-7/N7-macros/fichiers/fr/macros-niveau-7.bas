Attribute VB_Name = "Module1"
' Actu-Basics Excel, Niveau 7 « Les macros » : procédures de la vidéo (données fictives).
' Une seule procédure par nom dans un module : importer ce fichier, puis lancer chaque macro avec F5 ou F8.

Sub MiseEnForme()
    Range("A1:C1").Select
    Selection.Font.Bold = True
    Columns("A:C").EntireColumn.AutoFit
End Sub

Sub Verifier()
    Range("D2").Select
    ActiveCell.FormulaR1C1 = "Vérifié"
End Sub

Sub VerifierIci()
    ActiveCell.FormulaR1C1 = "Vérifié"
    ActiveCell.Offset(1, 0).Range("A1").Select
End Sub

Sub LigneSuivante()
    ActiveCell.Offset(1, -3).Range("A1").Select
End Sub

Sub Titre()
    ' Titre de la feuille
    Range("A1").Value = "Contrats 2026"
    Range("A1").Font.Bold = True
    Range("A1").Font.Size = 14
End Sub

Sub MiseEnForme2()
    ' En-têtes en gras, colonnes ajustées
    Range("A1:C1").Font.Bold = True
    Columns("A:C").AutoFit
End Sub

Sub Commission1()
    Cells(2, 4).Value = Cells(2, 3).Value * 0.1
End Sub

Sub TotalNord()
    Dim total As Double
    total = Range("C2").Value + Range("C5").Value
    MsgBox "Primes du Nord : " & total
End Sub

Sub TotalPrimes()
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
    Dim i As Long, derniere As Long
    derniere = Cells(Rows.Count, 1).End(xlUp).Row
    For i = 2 To derniere
        If Cells(i, 3).Value >= 1500 Then
            Cells(i, 4).Value = Cells(i, 3).Value * 0.12
        Else
            Cells(i, 4).Value = Cells(i, 3).Value * 0.1
        End If
    Next i
End Sub

Sub Effacer()
    Range("D2:D7").ClearContents
End Sub

Sub TotalSud()
    Dim total As Double
    total = Cells(3, 3).Value + Cells(6, 3).Value
    Range("C8").Value = total
    MsgBox "Primes du Sud : " & total
End Sub

Sub Classer()
    Dim i As Long, derniere As Long
    derniere = Cells(Rows.Count, 1).End(xlUp).Row
    For i = 2 To derniere
        If Cells(i, 3).Value >= 1500 Then
            Cells(i, 4).Value = "Gros"
        Else
            Cells(i, 4).Value = "Petit"
        End If
    Next i
End Sub

Sub RapportMensuel()
    Dim i As Long, derniere As Long, total As Double
    Range("A1:D1").Font.Bold = True
    derniere = Cells(Rows.Count, 1).End(xlUp).Row
    For i = 2 To derniere
        If Cells(i, 3).Value >= 1500 Then
            Cells(i, 4).Value = Cells(i, 3).Value * 0.12
        Else
            Cells(i, 4).Value = Cells(i, 3).Value * 0.1
        End If
    Next i
    total = WorksheetFunction.Sum(Range("D2:D" & derniere))
    MsgBox "Commissions : " & total
End Sub
