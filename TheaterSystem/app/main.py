import Theater_System

movie_data_manager = Theater_System.Movie_Data_Manager()

theater = Theater_System.Theater_System()

#theater.setFreshSeat()
theater.runMenu()

DemocracyChoice = input("Do you want to go back to menu ? (Y/N): ").lower()
if DemocracyChoice == "y" :
    theater.runMenu()
