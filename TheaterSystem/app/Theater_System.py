import csv
import os
import random
import sys
class Movie_Data_Manager:
    @staticmethod
    def convert_number_to_genre(number):
        if number == "1":
            return "Horror"
        elif number == "2":
            return "Action"
        elif number == "3":
            return "Fantasy"
        elif number == "4":
            return "Romance"
        elif number == "5":
            return "Sci_Fi"

    _baseFileLocationMovieData = os.path.dirname(sys.executable)
    _fileLocationMovieData = os.path.join(_baseFileLocationMovieData,"../csv/data.csv")
    @property
    def fileLocationMovieData(cls):
        return "{}".format(os.path.abspath(cls._fileLocationMovieData))
    
    @fileLocationMovieData.setter
    def fileLocationMovieData(cls,file_location):
        cls._fileLocationMovieData = fileLocation
        

    @staticmethod
    def getGenre():
        listOfGenres = ["Horror","Action","Fantasy","Romance","Sci_Fi"]
        return listOfGenres

    @classmethod
    def getMovie(cls,genre):
        with open(cls._fileLocationMovieData,"r",newline="") as movieData:
            data = csv.reader(movieData)
            resultMovieList = []
            for row in data:
                if row[1] == genre:

                    resultMovieList.append(row)
            
        return resultMovieList

    @classmethod
    def addMovie(cls,MovieID,MovieGenre,MovieName,MovieDuration,MovieTime1,MovieTime2,MovieDate1,MovieDate2):
        with open(cls._fileLocationMovieData,"a",newline="") as movieData:
            # movie = ['Movie_ID', 'Movie_Genre', 'Movie_Name', 'Movie_Duration', 'Movie_Time_1', 'Movie_Time_2', 'Movie_Date_1', 'Movie_Date_2']

            movie = [MovieID,MovieGenre,MovieName,MovieDuration,MovieTime1,MovieTime2,MovieDate1,MovieDate2]
            data = csv.writer(movieData)

            data.writerow(movie)
    @classmethod
    def removeMovie(cls,movieID):
        with open(cls._fileLocationMovieData,'r',newline="") as movieData:
            reader = csv.reader(movieData)
            bigAllMovie = []
            for row in reader:
                if row[0] == movieID:
                    continue
                bigAllMovie.append(row)

        with open(cls._fileLocationMovieData,"w",newline="") as movieData:
            writer = csv.writer(movieData)
            for row in bigAllMovie:
                writer.writerow(row)
    @classmethod
    def addGenres(cls,listOfGenres, whatToBeAdded):
        listOfGenres.append(whatToBeAdded)

    def printGenres(listOfGenres):
        num = 1
        for genre in listOfGenres:
            print(f"{num}. {genre} ")
            num+=1

    @classmethod
    def print_available_movie (cls,genre):
        Number = 1
        List = 0
        MovieName = 2
        MovieDuration = 3
        MovieTime1 = 4
        MovieTime2 = 5
        MovieDate1 = 6
        MovieDate2 = 7
        print ("Available Movies: ")
        print ("No. | Movie Name | Movie Duration | Movie Time1 on Movie Date1 | Movie Time2 on Movie Date2")
        movie = cls.getMovie(f"{genre}")
        for i in movie:
            print(f"{Number}. {movie[List][MovieName]} | {movie[List][MovieDuration]} mins | {movie[List][MovieTime1]} on {movie[List][MovieDate1]} | {movie[List][MovieTime2]} on {movie[List][MovieDate2]}")
            Number += 1
            List += 1
class Seat_Data_Manager:
    _baseFileLocation = os.path.dirname(sys.executable)
    _fileLocation = os.path.join(_baseFileLocation,"../csv/seat.csv")
    def getFreshSeat():
        allOfTheSeat = [
        [1,2,3,4,5,6,7,8,9,10], #A (1.Num) (1.9 = A9)
        [1,2,3,4,5,6,7,8,9,10], #B
        [1,2,3,4,5,6,7,8,9,10], #C
        [1,2,3,4,5,6,7,8,9,10], #D
        [1,2,3,4,5,6,7,8,9,10], #E
        [1,2,3,4,5,6,7,8,9,10], #F
        [1,2,3,4,5,6,7,8,9,10], #G
        [1,2,3,4,5,6,7,8,9,10], #H
        [1,2,3,4,5,6,7,8,9,10], #I
        [1,2,3,4,5,6,7,8,9,10], #J
        ]   
        return allOfTheSeat

    @classmethod
    def setFreshSeat(cls):
        with open(cls._fileLocation,"w",newline="") as file:
            writer = csv.writer(file)
            writer.writerows(cls.getFreshSeat())

    @staticmethod
    def convertLetterToNumber(letter):
        letter = letter.lower()
        if letter == "a":
            return 0
        elif letter == "b":
            return 1
        elif letter =="c":
            return 2
        elif letter =="d":
            return 3
        elif letter == "e":
            return 4
        elif letter == "f":
            return 5
        elif letter == "g":
            return 6
        elif letter == "h":
            return 7
        elif letter == "i":
            return 8
        elif letter == "j":
            return 9
        
    @classmethod
    def bookSeat(cls,userDesiredSeatRow,userDesiredSeatNumber):
        userDesiredSeatRow = cls.convertLetterToNumber(userDesiredSeatRow)
        userDesiredSeatNumber -= 1
        with open(cls._fileLocation,"r",newline="") as file:
            reader = csv.reader(file)
            rowCounter = 0
            listOfRow = []
            for row in reader:
                listOfRow.append(row)
                if rowCounter == userDesiredSeatRow:
                    listOfRow[rowCounter][userDesiredSeatNumber] = "X"
                rowCounter+=1
        with open(cls._fileLocation,"w",newline="") as file:
            writer = csv.writer(file)
            writer.writerows(listOfRow)

    @classmethod
    def getSeat(cls):
        with open(cls._fileLocation,'r',newline="") as file:
            reader = csv.reader(file)
            allSeatList = []
            for row in reader:
                allSeatList.append(row)

        return allSeatList

    def printSeat(allOfTheSeat):
        letter = ["A","B","C","D","E","F","G","H","I","J"]
        tempNumLetter = 0
        for row in allOfTheSeat:
            print(f"{letter[tempNumLetter]}: ", end=" ")
            for colum in row:
                print(f"[{colum}]", end=" ")
            print("\n")
            tempNumLetter+=1

class Ticket_Data_Manager:
    _baseFileLocation = os.path.dirname(sys.executable)
    _fileLocationTicket = os.path.join(_baseFileLocation,"../csv/ticketStorage.csv")

    @classmethod
    def generateTicket(cls):
        someList = cls.ComfirmationList
        ticket = f"{someList[2]}-{random.randint(0,1001)}"
        someList.insert(0,ticket)
        cls.ComfirmationList = someList


    @classmethod
    def addTicketToStorage(cls,comfirmationList):
        with open(cls._fileLocationTicket,"w",newline="") as file:
            writer = csv.writer(file)
            writer.writerow(comfirmationList)

    @classmethod
    def searchTicket(cls,ticketID):
        with open(cls._fileLocationTicket,"r",newline="") as file:
            reader = csv.reader(file)
            someRandomList = []
            for row in reader:
                if row[0] == ticketID:
                    someRandomList.append(row)
            if len(someRandomList) > 0:
                return someRandomList
            else:
                return None
class Theater_System(Movie_Data_Manager,Seat_Data_Manager,Ticket_Data_Manager):
    @classmethod
    def runMenu(cls):
        print("Menu")
        print("1. Book a Movie")
        print("2. Check Booking")
        print("3. Exit")

        while True:
            userChoice = input("What would you like to do?:")
            if userChoice not in ["1", "2", "3"]:
                print("Invalid choice. Please enter a number between 1 and 3.")
            elif userChoice == "1":
                cls.runBookAMovie()
                cls.runSomething()
                break
            elif userChoice == "2":
                cls.runCheckBooking()
                break
            elif userChoice == "3":
                pass
            
   


            
    @classmethod
    def runCheckBooking(cls):
        print("Checking your Booked Movie!")
        userTicketID= input("Please Enter the Ticket ID you recieved on the Reciept: ")

        result = cls.searchTicket(userTicketID)
        if result:
            print(f"with ticket ID: {userTicketID}")
            print(f"You book {result[0][1]} at {result[0][2]} on {result[0][3]} with seat row {result[0][4]} and seat number {result[0][5]}")
        else:
            print("Ticket Not Found")

    # listOfGenres = ["Horror","Action","Fantasy","Romance","Sci_Fi"]
    @classmethod
    def runBookAMovie(cls):
        while True:  # genre loop
            SomeList = []

            # List of 5 available movie genre
            
            cls.printGenres(Movie_Data_Manager.getGenre()) #1. Horror, 2.Action...., 5. Sci_Fi
            Genre = input("Choose your genre: ")

            if Genre not in ["1","2","3","4","5"]:
                print("Invalid Choice. Please enter 1-5.")
                continue
            # Horror
            else:
                genre = cls.convert_number_to_genre(Genre)
                movie = cls.getMovie(genre)
                cls.print_available_movie(genre)
                while True:  # movie loop
                    HorrorMovieChoice = input("Choose your movie (1-4, or 0 to pick genre again): ")
                    if HorrorMovieChoice == "0":
                        break
                    if HorrorMovieChoice == "1":
                        SomeList.append(movie[0][2])
                    elif HorrorMovieChoice == "2":
                        SomeList.append(movie[1][2])
                    elif HorrorMovieChoice == "3":
                        SomeList.append(movie[2][2])
                    elif HorrorMovieChoice == "4":
                        SomeList.append(movie[3][2])
                    else:
                        print("Invalid Choice.")
                        continue


                    while True:  # showtime loop
                        Showtime = input("Choose your show time (1-2, or 0 to pick movie again): ")
                        if Showtime == "0":
                            SomeList.clear()
                            break
                        idx = int(HorrorMovieChoice) - 1
                        if Showtime == "1":
                            SomeList.append(movie[idx][4])
                            SomeList.append(movie[idx][6])
                        elif Showtime == "2":
                            SomeList.append(movie[idx][5])
                            SomeList.append(movie[idx][7])
                        else:
                            print("Invalid Choice.")
                            continue

                        print("Available Seats")
                        Seat_Data_Manager.printSeat(Seat_Data_Manager.getSeat())
                        while True:
                            userDesiredSeatRow = input("Which seat row do you prefer? (A-J): ").upper()
                            if userDesiredSeatRow not in ["A","B","C","D","E","F","G","H","I","J"]:
                                print("Invalid Choice.")
                            else:
                                break

                        while True:
                            try:
                                userDesiredSeatNumber = int(input("Which seat number do you prefer? (1-10): "))
                                if userDesiredSeatNumber not in [1,2,3,4,5,6,7,8,9,10]:
                                    print("Invalid Choice.")
                                else:
                                    break
                            except:
                                print("Invalid Choice.")
                        cls.bookSeat(userDesiredSeatRow, userDesiredSeatNumber)
                        SomeList.append(userDesiredSeatRow)
                        SomeList.append(userDesiredSeatNumber)
                        cls.ComfirmationList = SomeList
                        cls.generateTicket() 

                        return

                    if HorrorMovieChoice == "0":
                        break

    
    @property
    @classmethod
    def ComfirmationList(cls):
        return cls.ComfirmationList
    @ComfirmationList.setter
    @classmethod
    def ComfirmationList(cls,localList):
        cls.ComfirmationList = localList

    
    @classmethod
    def someList(cls):
        someList = cls.ComfirmationList
        return someList
    
    @classmethod
    def runSomething(cls):

        print(f"You have book {cls.ComfirmationList[1]} at {cls.ComfirmationList[2]} on {cls.ComfirmationList[3]} with seat row {cls.ComfirmationList[4]} and seat number {cls.ComfirmationList[5]} ")
        print(f"Here is your Ticket ID: {cls.ComfirmationList[0]}")


        theater = "KonKhmerMovie"
        total = 5
        while True:

            print(" PAYMENT ")
            print("1. Visa / Mastercard")
            print("2. Cash")
            print("3. Bakong QR Code")
            print("4. ABA Pay")
            print("5. Wing Money")

            choice = input("\nChoose payment method: ")

            if choice == "1":
                card = input("Enter 16-digit card number: ")
                exp  = input("Expiration date (MM/YY): ")
                cvv  = input("CVV: ")
                print("\nPayment Successful!")
                cls.addTicketToStorage(cls.ComfirmationList)
                break

            elif choice == "2":
                print("\nPayment Successful!")
                print("Please pay $" + str(total) + " at the cashier.")
                cls.addTicketToStorage(cls.ComfirmationList)
                break

            elif choice == "3":
                print("\n+------------------+")
                print("       ┌──────────────────────┐")
                print("       │  ▄▄▄  █▄█  ▄  ▄▄▄  │")
                print("       │  █ █  █ █  █  █ █  │")
                print("       │  ▀▀▀  ▀▀▀  ▀  ▀▀▀  │")
                print("       │    [CINEMA]      │")
                print("       │  ▄▄▄  █ █  ▄  ▄▄▄  │")
                print("       │  █ █  █▄█  █  █ █  │")
                print("       │  ▀▀▀  ▀▀▀  ▀  ▀▀▀  │")
                print("       └──────────────────────┘")
                print("+------------------+")
                confirm = input("\nAre you sure you want to pay $" + str(total) + " to " + theater + "? (Y/N): ")
                if confirm.upper() == "Y":
                    print("Payment Successful!")
                    cls.addTicketToStorage(cls.ComfirmationList)
                    break
                else:
                    print("Payment cancelled.")
                    break

            elif choice == "4":
                confirm = input("Are you sure you want to pay $" + str(total) + " to " + theater + "? (Y/N): ")
                if confirm.upper() == "Y":
                    print("Payment Successful!")
                    cls.addTicketToStorage(cls.ComfirmationList)
                    break
                else:
                    print("Payment cancelled.")
                    break

            elif choice == "5":
                confirm = input("Are you sure you want to pay $" + str(total) + " to " + theater + "? (Y/N): ")
                if confirm.upper() == "Y":
                    print("Payment Successful!")
                    cls.addTicketToStorage(cls.ComfirmationList)
                    break
                else:
                    print("Payment cancelled.")
                    break

            else:
                print("Invalid choice.")


        
        
    
    
    

    
    

    
    

    
    
    



