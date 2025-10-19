import csv,random
#Author: Athiyah Zakir
#Date: 21/11/2024
#Student ID: 20233000/2120583

# Task A: Input Validation
def validate_date_input():
    """
    Prompts the user for a date in DD MM YYYY format, validates the input for:
    - Correct data type
    - Correct range for day, month, and year
    """
    # Initialisation
    dates = []
    range = [(1,31),(1,12),(2000,2024)]
    input_dict = { # holding information in dictionary to edit easily
        'day': 'dd', 
        'month': 'MM',
        'year': 'YYYY'
        }
    #Process and Output
    for i,(key,value) in enumerate(input_dict.items()): #for loop to shorten code efficeintly and enumerate to navigate items
        while True:
            try:
                key = int(input(f"Please enter the {key} of the survey in the format {value}: "))
                if range[i][0] <= key <= range[i][1]:
                    dates.append(key)
                    break
                else:
                    print(f"Out of range - values must be in the range {range[i][0]} to {range[i][1]}.")
            except ValueError:
                print("Integer required")
        
    return dates


def validate_continue_input():
    """
    Prompts the user to decide whether to load another dataset:
    - Validates "Y" or "N" input
    """
    global file_path #global variables to be able to use the variables all over
    Dataset = ["traffic_data16062024","traffic_data21062024"]
    random.shuffle(Dataset)
    file_path = f"r'{Dataset[0]}.csv'"

# Task B: Processed Outcomes
def process_csv_data(file_path):
    """
    Processes the CSV data for the selected date and extracts:
    - Total vehicles
    - Total trucks
    - Total electric vehicles
    - Two-wheeled vehicles, and other requested metrics
    """
    with open(file_path, mode='r') as file:
        Datefile = csv.DictReader(file)
        Trafficdata = list(Datefile)


    #Initialisation
    busiest_time = {}
    peak = [0] * 24
    Tdata = {
        'total_vehicle': 0, 
        'trucks': 0,
        'electric_vehicle': 0,
        'two_wheeled_vehicle': 0,
        'Buses_north_elm': 0,
        'straight_vehicle': 0,
        'over_speed_limit': 0,
        'elm_vehicles': 0,
        'hanley_vehicles': 0,
        'scooters_elm': 0,
        'rain_hours': 0,
        'total_bicycles' : 0
    }

    #process
    for row in Trafficdata:
        Tdata['total_vehicle'] += 1
        
        if int(row['JunctionSpeedLimit']) - int(row['VehicleSpeed']) < 0:
            Tdata['over_speed_limit'] += 1 
         
        if row['VehicleType'].lower() == 'truck':
            Tdata['trucks'] += 1
                
        if row['elctricHybrid'].lower() == 'true':
            Tdata['electric_vehicle'] += 1
                
        if row['VehicleType'].lower() in ['motorcycle', 'bicycle', 'scooter']:
            Tdata['two_wheeled_vehicle'] += 1
            
        if row['travel_Direction_in'] == row['travel_Direction_out']:
            Tdata['straight_vehicle'] += 1
                
        if row['JunctionName'] == 'Elm Avenue/Rabbit Road':
            Tdata['elm_vehicles'] += 1
            if row['VehicleType'].lower() == 'scooter':
                Tdata['scooters_elm'] += 1
                
        if row['JunctionName'] == 'Elm Avenue/Rabbit Road':
            if row['VehicleType'].lower() == 'buss':
                if row['travel_Direction_in'].upper == 'N':
                    if row['travel_Direction_out'].upper == 'N':
                        Tdata['Buses_north_elm'] += 1
                
        elif row['JunctionName'] == 'Hanley Highway/Westway':
            Tdata['hanley_vehicles'] += 1
            
        if row['VehicleType'].lower() in [ 'bicycle']:
            Tdata['total_bicycles'] += 1
            
        if row['JunctionName'] == 'Hanley Highway/Westway':
            Hour = int(row['timeOfDay'].split(':')[0])  
            peak[Hour] += 1  
            busiest_time[f'{Hour}:00:00 to {Hour+1}:00:00'] = peak[Hour]
            
        if row['Weather_Conditions'].lower() == 'rain':
            Tdata['rain_hours'] += 1
            
    #Calculations
    average_bicycles_per_hour = round(Tdata['total_bicycles']/ 24) #round id used to round up the interger values
    truckpercentage = round((Tdata['trucks']/Tdata['total_vehicle'])*100)
    scooter_elmp_percentage = int((Tdata['scooters_elm']/Tdata['elm_vehicles'])*100)
    busiest_hour = max(peak)
    def peak_time(busiest_time,busiest_hour):
        "this function is used to find all the times of peak hours"
        prime = []
        for key,value in busiest_time.items():
            if value == busiest_hour:
                prime.append(key)
            else:
                pass
        return (", ".join(prime))
    
    #Process output        
    line = 0
    global outcomes
    outcomes = []
    def print_and_collect(line,outcome):
        "this function is to append the lins to outcome"
        outcome.append(line)
    #append output 
    print_and_collect(f"data file selected is {file_path}",outcomes)
    print_and_collect(f"The total number of vehicles recorded for this date is {Tdata['total_vehicle']}",outcomes)
    print_and_collect(f"The total number of trucks recorded for this date is {Tdata['trucks']}",outcomes)
    print_and_collect(f"The total number of electric vehicles for this date is {Tdata['electric_vehicle']}",outcomes)
    print_and_collect(f"The total number of two-wheeled vehicles for this date is {Tdata['two_wheeled_vehicle']}",outcomes)
    print_and_collect(f"The total number of buses leaving Elm Avenue/Rabbit Road heading North is {Tdata['Buses_north_elm']}",outcomes)
    print_and_collect(f"The total number of vehicles through both junctions not turning left or right is {Tdata['straight_vehicle']}",outcomes)
    print_and_collect(f"The percentage of total vehicles recorded that are trucks for this date is {truckpercentage}%",outcomes)
    print_and_collect(f"The average number of bikes per hour for this date is {average_bicycles_per_hour}",outcomes)
    print_and_collect(f"The total number of vehicles recorded as over the speed limit for this date is {Tdata['over_speed_limit']}",outcomes)
    print_and_collect(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {Tdata['elm_vehicles']}",outcomes)
    print_and_collect(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {Tdata['hanley_vehicles']}",outcomes)
    print_and_collect(f"{scooter_elmp_percentage}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.",outcomes)
    print_and_collect(f"The highest number of vehicles in an hour on Hanley Highway/Westway is {busiest_hour}",outcomes)
    print_and_collect(f"The most vehicles through Hanley Highway/Westway were recorded between {peak_time(busiest_time,busiest_hour)}",outcomes) 
    print_and_collect(f"The number of hours of rain for this date is {Tdata['rain_hours']}",outcomes)
    pass # Logic for processing data goes here

def display_outcomes(outcomes):
    """
    Displays the calculated outcomes in a clear and formatted way.
    """
    for outcome in outcomes:
        print(outcome)
        
    pass  # Printing outcomes to the console


# Task C: Save Results to Text File
def save_results_to_file(outcomes, file_name="results.txt"):
    """
    Saves the processed outcomes to a text file and appends if the program loops.
    """
    #text file
    f = open("results.txt", "w")
    for outcome in outcomes:
        f.write(outcome + "\n")
    f.close()
    pass  
            
def main_process():
    file_path = r'traffic_data15062024.csv'
    while True:
        result = validate_date_input() # date is returned and is result
        file_date = file_path.split('traffic_data')[1].split('.')[0]# take the number of date
        formatted_date = f"{result[0]:02}{result[1]:02}{result[2]}"
        if file_date == formatted_date: # check if file path date is equal to date
            print("The file path matches the date.")
            process_csv_data(file_path)
            display_outcomes(outcomes)
            save_results_to_file(outcomes, file_name="results.txt")
        else:
            print("The file path does not match the date.")
            end = input("Would you like to reload another data set (Y or N): ").lower()
            if end == 'y':
                validate_continue_input()
            elif end == 'n':
                print("Thank you!!!")
                break
    
#------------ MAIN BODY PROGRAM -----------#
print("Welcome to acessing trafic data!")
main_process()  
    

