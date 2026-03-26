import database
class Task:
    def __init__(self, name, priority):
        self.name=name
        self.priority=priority.capitalize()
        self.is_completed=False

    def get_reward(self):
        rewards={"Low":10, "Medium":25, "High":40}
        return rewards.get(self.priority, 0)

class VirtualPet:
    def __init__(self, name, fur_colour):
        self.name=name
        self.fur_colour=fur_colour
        self.satisfaction=50.0
        self.food_level=50.0

    def complete_task(self, task):
        if not task.is_completed:
            task.is_completed=True
            reward_points=task.get_reward()

            self.food_level=min(100.0, self.food_level + (reward_points * 0.4))
            self.satisfaction=min(100.0, self.satisfaction + (reward_points * 0.6))

            print(f"Ai completat: '{task.name}' ({task.priority})")
            print(f"{self.name} a primit {reward_points} puncte")
            self.show_status()
        else:
            print(f"Task-ul {task.name} este deja completat")

    def show_status(self):
        print(f"[{self.name} | Culoare: {self.fur_colour}] Hrana: {self.food_level:.1f}% | Satisfactie: {self.satisfaction:.1f}%\n")


if __name__ == "__main__":
    database.init_db()
    print("Bine ai venit la Purrductive!")
    saved_pet_data=database.load_pets()
    if saved_pet_data is None:
        print("Inainte de a incepe sa iti organizezi si rezolvi task-urile, te invit sa adopti un animal")
        user_pet_name=input("Ce nume vrei sa poarte noul tau prieten?")
        user_fur_colour=input(f"Ce culoare sa aiba blanita lui {user_pet_name}?")

        my_pet=VirtualPet(name=user_pet_name, fur_colour=user_fur_colour)
        print(f"Felicitari! L-ai adoptat pe {my_pet.name} cu succes!")

        database.save_pets(my_pet)

    else:
        name, fur_colour, satisfaction, food_level=saved_pet_data
        my_pet=VirtualPet(name=name, fur_colour=fur_colour)
        my_pet.satisfaction=satisfaction
        my_pet.food_level=food_level
        print(f"{my_pet.name} te asteapta!")
    print("Status initial:")
    my_pet.show_status()

    task1=Task("Termina de invatat pentru examen", priority="High")
    my_pet.complete_task(task1)

    database.save_pets(my_pet)
    print("Progresul a fost salvat!")

    #task2=Task("Curatenie pe birou", priority="Medium")
    #task3=Task(name="Cumpara bilete pentru concert", priority="Low")

    #my_pet.complete_task(task1)
    #my_pet.complete_task(task2)
