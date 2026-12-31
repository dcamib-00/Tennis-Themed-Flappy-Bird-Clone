import os
import json

template = {
    "high_score": 0
}

class player_data():
    def __init__(self, filename):
        self.high_score = 0
        self.filename = filename
        
        os.makedirs("save_files", exist_ok=True)
        
        self.file_path = os.path.join("save_files", self.filename)
        self.data = self.load_data()
    
    def save_data(self):
        
        new_data = {
            "high_score": self.high_score
        }
        
        try:
            with open(self.file_path, 'w') as file:
                
                json.dump(new_data, file)
                
        except (IOError, json.JSONEncodeError) as e:
            print(f"Error saving JSON: {str(e)}")
        
    def load_data(self):
        try:
            with open(self.file_path, "r") as file:
                
                existing_data = json.load(file)
                self.high_score = existing_data["high_score"]
                
                return existing_data
            
        except FileNotFoundError:
            
            with open(self.file_path, "w") as file:
                json.dump(template, file)
            
            with open(self.file_path, "r") as file:
                return json.load(file)
        
        