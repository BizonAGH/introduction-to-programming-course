# Lab 06 notes

Name: Bartosz Bizoń

## Class

Command used to execute the script:
python scene_report.py

Two report rows I checked against the rules:
Row 2 = A,5,400. 5 is < 20 and 400 > 0 so the output is A,ELIGIBLE which matches with the scene_review.csv
Row 3 = B,90,100. 90 > 20 and 100 > 0  so the output is B,CLOUDYwhich matches with the scene_review.csv

Observed counts at a limit of 20:
{'ELIGIBLE': 5, 'CLOUDY': 1, 'INVALID': 2}

My explanation of one loop, return, or repeated record decision:
In review_scenes for every scene in record the function checks the status of the scene compared to the max coud and then saves the scene id and tatus in the dictonary within and adds it to a list. After all scenes are reviewed loop ends and function returns a list of dictionaries

Agreed stopping point, if setup or time prevented completion:
Completed all class tasks (C1–C3 and comparison)

- Why `return results` belongs after the loop.
Placing return inside the for loop exits the function the first time return is triggered returning one element list instead of processing all eight records. Placing return after the loop makes sure every scene is evaluated.

- Why a function can execute without an exception and still produce the wrong report.
Python only checks simple things like if the action you did makes sense in the code so you don't devide a string by a number. Python cannot check logical errors like wrong boundaries in a if or retun inside of the loop.

- Why both records labeled A belong in the result.
Becouse there are two seperate from each other records that have the same name. The function must process and preserve every input record in order rather than overwriting or skipping duplicate IDs.

## At home

Predicted selected labels and sizes at an individual limit of 250 MB, before running:
H1      250
H3      150
H1      100

Observed saved rows, and any explanation of a mismatch:
H1      250
H3      150
H1      100

Prediction and observed result at 100 MB:
Predicted:
H1      100
Observed:
H1      100
Record included: H1      100
Record excludede: H1      250

One suggestion I accepted or changed and the example that checked it, or my own check if I used no LLM:
I did not use and LLM. In home section I changed the max size_mb to 449 to check the boundary case. In this example the record H7,15,450 should not be accepted. As expected code run correctly and it did not accept the record.
