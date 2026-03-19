import cv2


def main():
  while True:
    image_path  = input("Enter the path to your image")
    print(image_path)
    image = cv2.imread(image_path)
    if image is not None:
      print("\nimage loaded successfully")
      print("""\nChoice:
      \n 1-> to view the image.
      \n 2-> to convert it to grayscale and save the image.
      \n 0-> to quit the program
      """)
      try:
        choice = int(input("Enter your choice: "))
      except ValueError:
        print("Please enter a valid choice")
        continue

      if choice < 0 or choice >2:
        print("Please enter a valid choice")
        continue

      match choice:
        case 1:
          cv2.imshow("image showing",image)
          cv2.waitKey(0)
          cv2.destroyAllWindows()
        case 2:
          image_extensino = image_path.split(".")[-1]
          output_image_name = input("Enter the image name ")
          image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
          cv2.imwrite(output_image_name +"."+ image_extensino,image)
        case 0:
          print("Thanks for using our program")
          break
    else:
      print("\nImage Not Found")
      print("Please enter a valid image path.")
      continue



if __name__ == "__main__":
  main()