from pyscript import display, document


def Cal(e):
    
    name = document.getElementById("name").value #Gets the student name

    grade = document.getElementById("grade").value #Gets the student grade

    s1 = float(document.getElementById("subject1").value or 0) * 4 #Gets the weighted score for subject 1

    s2 = float(document.getElementById("subject2").value or 0) * 4 #Gets the weighted score for subject 2

    s3 = float(document.getElementById("subject3").value or 0) * 4 #Gets the weighted score for subject 3

    s4 = float(document.getElementById("subject4").value or 0) * 3 #Gets the weighted score for subject 4

    s5 = float(document.getElementById("subject5").value or 0) * 2 #Gets the weighted score for subject 5

    s6 = float(document.getElementById("subject6").value or 0) * 1 #Gets the weighted score for subject 6

    p1 = float(document.getElementById("subject1").value or 0) #Gets the score for subject 1

    p2 = float(document.getElementById("subject2").value or 0) #Gets the score for subject 2

    p3 = float(document.getElementById("subject3").value or 0) #Gets the score for subject 3

    p4 = float(document.getElementById("subject4").value or 0) #Gets the score for subject 4 

    p5 = float(document.getElementById("subject5").value or 0) #Gets the score for subject 5

    p6 = float(document.getElementById("subject6").value or 0) #Gets the score for subject 6

    collected2 = [p1, p2, p3, p4, p5, p6] #Collects the scores into a list

    average = (s1 + s2 + s3 + s4 + s5 + s6) / 18 #Calculates the general weighted average

    collected = [name, average, grade] #Collects the name and average into a list

    document.getElementById("output1").innerHTML = f"Student Name: {collected[0]}" #Displays the student name

    document.getElementById("output1.5").innerHTML = f"Grade: {collected[2]}" #Displays the student grade

    document.getElementById("output2").innerHTML = f"Science: {collected2[0]:.2f}" #Displays the score for Science

    document.getElementById("output3").innerHTML = f"Math: {collected2[1]:.2f}" #Displays the score for Math

    document.getElementById("output4").innerHTML = f"English: {collected2[2]:.2f}" #Displays the score for English

    document.getElementById("output5").innerHTML = f"Filipino: {collected2[3]:.2f}" #Displays the score for Filipino

    document.getElementById("output6").innerHTML = f"ICT: {collected2[4]:.2f}" #Displays the score for ICT

    document.getElementById("output7").innerHTML = f"PE: {collected2[5]:.2f}" #Displays the score for PE

    document.getElementById("output8").innerHTML = f"General Weighted Average: {collected[1]:.2f}" #Displays the general weighted average

    e.preventDefault() #PStops the browser from refreshing