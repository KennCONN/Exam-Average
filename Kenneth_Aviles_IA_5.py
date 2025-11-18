def main():

    def get_average():
        #gathering input
        score1=float(input("Enter 1st Score: "))
        score2=float(input("Enter 2nd Score: "))
        score3=float(input("Enter 3rd Score: "))
        #getting the average of the 3 scores
        average=(score1+score2+score3)/3
        return average

    #checking the average and displaying the message based on the average
    def check_average(average_score):
        if average_score>95:
            print(f"your average is {average_score:.2f},Congrats you did it!! :D")
        elif average_score >=85 and average_score <=95:
            print(f"your average is {average_score:.2f},Good Job, Your almost there, keep up the good work :)")
        elif average_score >=70 and average_score <=84:
            print(f"your average is {average_score:.2f},Good Effort, I know you can do better then this, keep trying :)")
        else:
            print(f"your average is {average_score:.2f},You need to study harder, lets get that score up!")

    #gathers the average into Student_average and checks it
    student_average=get_average()
    check_average(student_average)
main()



