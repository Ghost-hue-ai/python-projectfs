import json

file = "student record manaer/data/data.json"


def main():

    def add_students(name, age, grade, std_id):
        with open(file, "r") as f:
            file_data = json.load(f)
        for std_data in file_data:
            print(std_data["grade"])
            if std_data["std_id"] == std_id:
                print("this student already exist in the database: ")
                print(std_data)
                return
        print(type(file_data))
        file_data.append(
            {"name": name, "age": age, "grade": grade, "std_id": std_id})
        with open(file, "w") as f:
            json.dump(file_data, f, indent=4)

    def display_students():
        with open(file, "r") as f:
            file_data = json.load(f)
            for std_data in file_data:
                print(std_data, "\n")

    def get_studentBy_id(std_id):
        with open(file, "r") as f:
            file_data = json.load(f)

        for std_data in file_data:
            if std_data["std_id"] == std_id:
                print(std_data)
                return std_data, file_data
        else:
            print("student not found")
            return -1

    def update_student_data(std_id, data):
        std_data, file_data = get_studentBy_id(std_id)
        std_data["name"] = data["name"] if data["name"] != "" else std_data["name"]
        std_data["age"] = data["age"] if data["age"] != "" else std_data["age"]
        std_data["grade"] = data["grade"] if data["grade"] != "" else std_data["grade"]

        print(std_data)

        with open(file, "w") as f:

            json.dump(file_data, f, indent=4)

    def delete_student_data(std_id):
        with open(file, "r") as f:
            file_data = json.load(f)

        print(file_data)

        for std_data in file_data:
            if std_data["std_id"] == std_id:
                file_data.remove(std_data)
                break

        else:
            print("student not found")
            return

        with open(file, "w") as f:
            json.dump(file_data, f, indent=4)

    while True:
        print(
            "\n 1)for adding student \n 2)for viewing all the student \n 3)updating a student data \n 4)delete a student data \n 5)view student data via thier id \n 6)to exit the program"
        )
        choice = int(input("   choose a number : "))

        match (choice):
            case 1:
                # name age grade std_id

                name = str(input("enter the name of the student: "))
                age = int(input("enter the age of the student: "))
                grade = str(input("enter the grade of the student: "))
                std_id = int(input("enter the std id of the student: "))

                add_students(name, age, grade, std_id)
            case 2:
                display_students()
            case 3:
                std_id = int(input("enter the student id of the student you want to update: "))
                print("press enter if you don't want to update some value")
                name = input("enter a new name for the student: ")
                age = int(input("enter the new ae of the student: "))
                grade = input("enter a new grade of the student: ") 
                
                data = {
                  "name" : name,
                  "age" : age,
                  "grade": grade
                }

                update_student_data(std_id,data)
            case 4:
                std_id = int(
                    input("enter the student id of the student you want to delete :")
                )
                delete_student_data(std_id)
            case 5:
                std_id = int(input("enter the student id of a student: "))
                get_studentBy_id(std_id)
                input("press enter to continue: ")
            case 6:
                break
            case _:
                print("invalid input")


if __name__ == "__main__":
    main()
