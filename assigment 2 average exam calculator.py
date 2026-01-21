#Asssigment: average to calculate the average of exam scores
#Autor: Harrydson Zambrano
#Write a program that allow the user to enter  a series of exam scores.
def main():
    # always program goes down here
    total_score = 0
    count = 0
    sentinel = 9999

    while True:
            # user entry the data picking options
            print("if you want exit the program use 9999")
            score = float(input("Enter an exam score : "))
            if score == sentinel:
                break
            #operation that let calculate the average
            elif 0 <= score <= 100:
                total_score += score
                count += 1
            #sign for invalid data
            else:
                print("Invalid score. Please enter a score between 0 and 100.")
    if count > 0:
        average_score = total_score / count
        print(f"Number of scores entered: {count}")
        print(f"Average score: {average_score:.1f}")
    else:
        print("Enter valid score.")

if __name__ == "__main__":
    main()
