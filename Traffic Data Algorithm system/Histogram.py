import w2120583
import tkinter as tk
import csv

# Task D: Histogram Display
class HistogramApp:
    def __init__(self, traffic_data, date):
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.traffic_data = traffic_data  # A list of 2 lists: [Junction1, Junction2]
        self.date = date  # Date as a string
        self.root = tk.Tk()  # Create a Tkinter root window
        self.root.title("Traffic Histogram")  # Window title
        self.root.configure(bg="#e8e8e8")  # Set background color
        self.canvas = tk.Canvas(self.root, width=1000, height=600, bg="#e8e8e8")
        self.canvas.pack()  # Add canvas to root window
        self.draw_histogram()
        self.add_legend()

    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        max_value = max(max(self.traffic_data[0]), max(self.traffic_data[1]))
        scale_factor = 300 / max_value  # Scaling bar heights to fit canvas
        bar_width = 15  # Width of each bar
        bar_spacing = 5 # Spacing between bars
        x_start = 60 # Start position of bars on the x-axis
        y_base = 500  # Base position of the bars (bottom y-axis)

        # Title
        self.canvas.create_text(
            325, 30, text=f"Histogram of Vehicle Frequency per Hour ({self.date})",
            font=("Aptos Display", 16, "bold"), fill="#5D5D5D"
        )
        
        # x axis tile
        self.canvas.create_text(
        500, 535, text=f"Hours 00:00 to 24:00",
        font=("Aptos Display", 11, "bold"), fill="grey"
        )



        # Draw bars and hour labels
        for i in range(24):  # Loop over 24 hours
            # Green bar for Junction 1
            bar_height1 = self.traffic_data[0][i] * scale_factor
            self.canvas.create_rectangle(
                x_start + i * (bar_width * 2 + bar_spacing),
                y_base - bar_height1,
                x_start + i * (bar_width * 2 + bar_spacing) + bar_width,
                y_base,
                fill="#B8F6B3", outline="grey"
            )
            self.canvas.create_text(
                x_start + i * (bar_width * 2 + bar_spacing) + bar_width / 2,
                y_base - bar_height1 - 10,
                text=str(self.traffic_data[0][i]), font=("Arial", 8),fill="#3FAF3F"
            )

            # Red bar for Junction 2
            bar_height2 = self.traffic_data[1][i] * scale_factor
            self.canvas.create_rectangle(
                x_start + i * (bar_width * 2 + bar_spacing) + bar_width ,
                y_base - bar_height2,
                x_start + i * (bar_width * 2 + bar_spacing) + 2 * bar_width,
                y_base,
                fill="#F9A8A8", outline="grey"
            )
            self.canvas.create_text(
                x_start + i * (bar_width * 2 + bar_spacing) + bar_width + bar_width / 2 ,
                y_base - bar_height2 - 10,
                text=str(self.traffic_data[1][i]), font=("Arial", 8),fill = "#B22222"
            )
            

            # Hour labels
            self.canvas.create_text(
                x_start + i * (bar_width * 2 + bar_spacing) + bar_width,
                y_base + 15,
                text=f"{i:02}", font=("Arial", 8)
            )
            
             # Draw axes
        self.canvas.create_line(60, y_base, 900, y_base, width=1,fill = "#5D5D5D")  # x-axis

    def add_legend(self):
        """
        Adds a legend to the histogram to indicate which bar corresponds to which junction.
        """
        self.canvas.create_rectangle(60, 60, 80, 80, fill="#B8F6B3", outline="grey")
        self.canvas.create_text(85, 72, text="Elm Avenue/Rabbit Road", font=("Aptos Display", 14),fill = "#5D5D5D", anchor="w")
        self.canvas.create_rectangle(60, 90, 80, 110, fill="#F9A8A8", outline="grey")
        self.canvas.create_text(85, 102, text="Hanley Highway/Westway", font=("Aptos Display", 14),fill = "#5D5D5D", anchor="w" )

    def run(self):
        """
        Runs the Tkinter main loop to display the histogram.
        """
        self.root.mainloop()
        


# Task E: Code Loops to Handle Multiple CSV Files
class MultiCSVProcessor:
    def __init__(self):
        """
        Initializes the application for processing multiple CSV files.
        """
        self.current_data = None
        self.outcomes = []
        self.file_path = ""

    def clear_previous_data(self):
        """
        Clears data from the previous run to process a new dataset.
        """
        self.outcomes = []
        print("Cleared previous data.")

    def load_csv_file(self, file_path):
        """
        Loads a CSV file and processes its data.
        """
        self.file_path = file_path
        print(f"Loading data from {file_path}...")
        self.process_csv_data(file_path)
        self.display_outcomes()
        self.save_results_to_file()

    def process_csv_data(self, file_path):
        """
        Processes the CSV data for the selected file and extracts required metrics.
        """
        try:
            with open(file_path, mode='r') as file:
                date_file = csv.DictReader(file)
                traffic_data = list(date_file)
        except FileNotFoundError:
            print(f"File {file_path} not found.")
            return

        # Original logic from the provided code
        busiest_time = {}
        peak = [0] * 24
        tdata = {
            'total_vehicle': 0,
            'trucks': 0,
            'electric_vehicle': 0,
            'two_wheeled_vehicle': 0,
            'buses_north_elm': 0,
            'straight_vehicle': 0,
            'over_speed_limit': 0,
            'elm_vehicles': 0,
            'hanley_vehicles': 0,
            'scooters_elm': 0,
            'rain_hours': 0,
            'total_bicycles': 0
        }

        for row in traffic_data:
            tdata['total_vehicle'] += 1
            if int(row['JunctionSpeedLimit']) - int(row['VehicleSpeed']) < 0:
                tdata['over_speed_limit'] += 1
            if row['VehicleType'].lower() == 'truck':
                tdata['trucks'] += 1
            if row['elctricHybrid'].lower() == 'true':
                tdata['electric_vehicle'] += 1
            if row['VehicleType'].lower() in ['motorcycle', 'bicycle', 'scooter']:
                tdata['two_wheeled_vehicle'] += 1
            if row['travel_Direction_in'] == row['travel_Direction_out']:
                tdata['straight_vehicle'] += 1
            if row['JunctionName'] == 'Elm Avenue/Rabbit Road':
                tdata['elm_vehicles'] += 1
                if row['VehicleType'].lower() == 'scooter':
                    tdata['scooters_elm'] += 1
            if row['JunctionName'] == 'Elm Avenue/Rabbit Road':
                if row['VehicleType'].lower() == 'buss':
                    if row['travel_Direction_in'].upper() == 'N' and row['travel_Direction_out'].upper() == 'N':
                        tdata['buses_north_elm'] += 1
            elif row['JunctionName'] == 'Hanley Highway/Westway':
                tdata['hanley_vehicles'] += 1
                hour = int(row['timeOfDay'].split(':')[0])
                peak[hour] += 1
                busiest_time[f'{hour}:00:00 to {hour+1}:00:00'] = peak[hour]
            if row['Weather_Conditions'].lower() == 'rain':
                tdata['rain_hours'] += 1

        busiest_hour = max(peak)

        def peak_time():
            return ", ".join([k for k, v in busiest_time.items() if v == busiest_hour])

        self.outcomes.append(f"Data file selected is {file_path}")
        self.outcomes.append(f"Total vehicles: {tdata['total_vehicle']}")
        self.outcomes.append(f"Vehicles exceeding speed limit: {tdata['over_speed_limit']}")
        self.outcomes.append(f"Trucks: {tdata['trucks']}")
        self.outcomes.append(f"Electric vehicles: {tdata['electric_vehicle']}")
        self.outcomes.append(f"Two-wheeled vehicles: {tdata['two_wheeled_vehicle']}")
        self.outcomes.append(f"Straight moving vehicles: {tdata['straight_vehicle']}")
        self.outcomes.append(f"Vehicles at Elm Avenue/Rabbit Road: {tdata['elm_vehicles']}")
        self.outcomes.append(f"Vehicles at Hanley Highway/Westway: {tdata['hanley_vehicles']}")
        self.outcomes.append(f"Scooters at Elm Avenue: {tdata['scooters_elm']}")
        self.outcomes.append(f"Buses going North at Elm Avenue: {tdata['buses_north_elm']}")
        self.outcomes.append(f"Rainy hours: {tdata['rain_hours']}")
        self.outcomes.append(f"Busiest hours: {peak_time()}")

    def display_outcomes(self):
        """
        Displays the calculated outcomes in a clear and formatted way.
        """
        print("\n".join(self.outcomes))

    def save_results_to_file(self, file_name="results.txt"):
        """
        Saves the processed outcomes to a text file.
        """
        with open(file_name, "a") as file:
            file.write("\n".join(self.outcomes) + "\n")
        print(f"Results saved to {file_name}")

    def handle_user_interaction(self):
        """
        Handles user input for processing multiple files.
        """
        while True:
            rerun  = input("would you like to run the program with a different file path(yes or no): ").strip()
            if rerun.lower() == "no":
                print("Exiting the program. Thank you!")
                break
            self.clear_previous_data()
            try:
                self.load_csv_file(file_path)
            except Exception as e:
                print(f"Error processing file: {e}")

    def process_files(self):
        """
        Main loop for handling multiple CSV files until the user decides to quit.
        """
        print("***********************************")
        self.handle_user_interaction()


# Example Usage for HistogramApp
if __name__ == "__main__":
    # Example traffic data: Junction 1 and Junction 2 hourly traffic
    try:
        Date = int(input("please enter date to display the histogram :"))
        def find_traffic_data(Date):
            ""
            if Date == 1562024:
                data = [[9, 10, 12, 16, 14, 18, 19, 25, 23, 31, 29, 27, 25, 29, 21, 32, 16, 24, 31, 31, 23, 19, 6, 4]
                            ,[12, 14, 16, 14, 15, 23, 22, 28, 29, 33, 29, 25, 29, 31, 19, 31, 19, 28, 39, 32, 23, 16, 8, 8]]
                tdate = "15/06/2024"

            elif Date == 16062024:
                data = [[1, 2, 2, 2, 3, 3, 2, 2, 2, 4, 1, 1, 3, 1, 3, 2, 6, 1, 1, 1, 3, 1, 3, 2],
                            [1, 5, 2, 1, 3, 1, 1, 1, 1, 2, 2, 3, 2, 2, 3, 1, 2, 2, 3, 2, 3, 2, 1, 3]]
                tdate = "16/06/2024"
                
            elif Date == 2162024:
                data = [[11, 9, 15, 19, 9, 15, 17, 27, 74, 59, 26, 25, 27, 33, 25, 11, 17, 52, 74, 34, 26, 21, 11, 14],
                            [14, 18, 18, 17, 9, 19, 22, 28, 59, 52, 31, 21, 30, 31, 26, 11, 21, 57, 71, 36, 28, 18, 18, 28]]
                tdate = "21/06/2024"
                
            else:
                print(f"No data found to create Histogram in the given date")
                
            return [data,tdate]
    except:
        print("No histogram data")
    
    traffic_data = find_traffic_data(Date)[0]
    date = find_traffic_data(Date)[1]

    app = HistogramApp(traffic_data, Date)
    app.run()
    
    processor = MultiCSVProcessor()
    processor.process_files()
