import random

RIGHT_DELEGATE = 1
RIGHT_WRITE    = 2
RIGHT_READ     = 4

NAMES_POOL = ["Petrenko", "Ivanov", "Cybulenko", "Smirnov", "Kuznetsov", "Sidorov", "Popov", "Vasiliev"]
ACTION_NAMES = {
    "read": RIGHT_READ,
    "write": RIGHT_WRITE,
    "grant": RIGHT_DELEGATE,
    "delegate": RIGHT_DELEGATE
}

class DACSystem:
    def __init__(self, num_subjects: int, num_objects: int):
        self.num_subjects = num_subjects
        self.num_objects = num_objects
        
        self.subjects = ["Admin"]
        available_names = [n for n in NAMES_POOL if n != "Admin"]
        random.shuffle(available_names)
        self.subjects.extend(available_names[:num_subjects - 1])
        
        self.objects = [f"Object_{i+1}" for i in range(num_objects)]
        
        self.matrix = {}
        for user in self.subjects:
            self.matrix[user] = {}
            for obj in self.objects:
                if user == "Admin":
                    self.matrix[user][obj] = 7
                else:
                    self.matrix[user][obj] = random.randint(0, 7)

    def decode_permissions(self, perm_int: int) -> str:
        if perm_int == 0:
            return "Full Denial"
        if perm_int == 7:
            return "Full Access"
        
        rights = []
        if (perm_int // RIGHT_READ) % 2 == 1:
            rights.append("Read")
        if (perm_int // RIGHT_WRITE) % 2 == 1:
            rights.append("Write")
        if (perm_int // RIGHT_DELEGATE) % 2 == 1:
            rights.append("Delegate Rights")
            
        return ", ".join(rights)

    def print_matrix(self):
        print("\n=== MATRIX OF ACCESS RIGHTS ===")
        header = f"{'Subject / Object':<20}" + "".join([f"{obj:<18}" for obj in self.objects])
        print(header)
        print("-" * len(header))
        for user in self.subjects:
            row = f"{user:<20}"
            for obj in self.objects:
                row += f"{self.decode_permissions(self.matrix[user][obj]):<18}"
            print(row)
        print("=" * len(header) + "\n")

    def check_permission(self, user: str, obj: str, required_bit: int) -> bool:
        val = self.matrix[user][obj]
        return (val // required_bit) % 2 == 1

    def run_session(self):
        while True:
            username = input("\nUser: ").strip()
            if username.lower() == "exit":
                print("Exiting DAC System simulation.")
                break
                
            if username not in self.subjects:
                print("Identification failed. Unknown user.")
                continue

            print(f"Identification succeeded. Welcome to the system, {username}!")
            print("Your permissions:")
            for obj in self.objects:
                print(f"  {obj}: {self.decode_permissions(self.matrix[username][obj])}")

            while True:
                cmd = input("\nAwaiting your commands> ").strip().lower()
                
                if cmd == "quit":
                    print(f"Session for user {username} ended. Goodbye!")
                    break

                elif cmd in ["read", "write"]:
                    obj_input = input("Which object is the operation performed on? ").strip()
                    obj_name = obj_input if obj_input.startswith("Object_") else f"Object_{obj_input}"
                    
                    if obj_name not in self.objects:
                        print(f"Error: Object '{obj_name}' does not exist.")
                        continue

                    required_bit = RIGHT_READ if cmd == "read" else RIGHT_WRITE
                    if self.check_permission(username, obj_name, required_bit):
                        print("Operation succeeded.")
                    else:
                        print("Operation denied. You do not have permission to perform this action.")

                elif cmd == "grant":
                    obj_input = input("For which object is the right being granted? ").strip()
                    obj_name = obj_input if obj_input.startswith("Object_") else f"Object_{obj_input}"
                    
                    if obj_name not in self.objects:
                        print(f"Error: Object '{obj_name}' does not exist.")
                        continue

                    if not self.check_permission(username, obj_name, RIGHT_DELEGATE):
                        print("Operation denied. You do not have 'Delegate Rights' permission for this object.")
                        continue

                    right_to_grant = input("Which right is being granted? (read/write/grant): ").strip().lower()
                    if right_to_grant not in ACTION_NAMES:
                        print("Error: Invalid right specified.")
                        continue

                    target_user = input("To which user is the right being granted? ").strip()
                    if target_user not in self.subjects:
                        print(f"Error: User '{target_user}' does not exist.")
                        continue

                    bit_mask = ACTION_NAMES[right_to_grant]
                    self.matrix[target_user][obj_name] |= bit_mask
                    print("Operation succeeded.")

                else:
                    print("Unknown command. Available commands: read, write, grant, quit")

if __name__ == "__main__":
    NUM_SUBJECTS = 5
    NUM_OBJECTS = 5

    dac = DACSystem(num_subjects=NUM_SUBJECTS, num_objects=NUM_OBJECTS)
    dac.print_matrix()
    dac.run_session()
