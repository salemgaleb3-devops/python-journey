##   Exceptions   ##
## try - except - else - finally
##   Advanced Example ###

the_file = None
the_tries = 5

while the_tries > 0 :

    try:  ## try to open the file

        print("Enter the file name with absolute path to open")

        print(f"you have {the_tries} tries left")

        print(r"Example: D:\Users\Public\files\filename.py")

        file_name_and_path = input("file name => : ").strip()  # .strip() لالغاء المسافات

        the_file = open(file_name_and_path, 'r')

        print(the_file.read())

        break

    except FileNotFoundError:

        print(" file not found please be sure that the name is valid")
        the_tries -= 1

    except :

        print("Error Happened")

    finally:

        if the_file is not None:

            the_file.close()


else:

        print("all tries completed")


