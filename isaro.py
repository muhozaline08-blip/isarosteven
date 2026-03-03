from pathlib import Path

class AcademicManagementSystem:
    
    def __init__(self, directory_path):
        # Store directory path
        self.directory_path = Path(directory_path)
        
        # Create directory if it does not exist
        self.directory_path.mkdir(parents=True, exist_ok=True)
        
        # Define students file path
        self.file_path = self.directory_path / "students.txt"
    
    
    def store_student_info(self, reg_no, name, level):
        # Open file in append mode
        with self.file_path.open("a") as file:
            file.write(f"RegNo: {reg_no}\n")
            file.write(f"Name: {name}\n")
            file.write(f"Level: {level}\n")
            file.write("------------------\n")
    
    
    def read_student_info(self):
        # Check if file exists
        if not self.file_path.exists():
            print("No student records found.")
            return
        
        # Read and display file content
        with self.file_path.open("r") as file:
            content = file.read()
            print("STORED STUDENT RECORDS")
            print("----------------------")
            print(content)