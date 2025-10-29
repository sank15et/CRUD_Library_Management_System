class Task:
    def __init__(self,title,description,status,due_date):
        self.title = title
        self.description = description
        self.status = status
        self.due_date = due_date
    def __str__(self):
        return f" ID: {self.id} | Title : {self.title} | Status : {self.status} | Due_date : {self.due_date}" 

class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1 #To generate unique tasl IDS

    def Create_task(self,title,description,status,due_date):
        task = Task(title,description,status,due_date)
        task.id  = self.next_id
        self.tasks[self.next_id] = task #self.task[3] = task
        self.next_id += 1
        return f"Task {task.id} created successfully"

    def read_task(self,task_id):
        task = self.tasks.get(task_id)
        if task:
            return task
        else:
            return f"Task with ID {task_id} not found"

    def update_task(self, task_id, title=None, description = None, status = None, due_date = None):
        task = self.tasks.get(task_id) 
        if task:
            if title:
                task.title = title
            if description:
                task.description = description
            if status:
                task.status = status
            if due_date:
                task.due_date = due_date
            return f"Task {task_id} updated successfully"    
        else:
            return f"Task with ID{task_id} not found"

    def delete_task(self,task_id):
        if task_id in self.tasks:
            del self.tasks[task_id]
            return f"Tsk {task_id} deleted successfully !"
        else:
            return f"Task with ID {task_id} not found."
        
Manager = TaskManager()
print(Manager.Create_task("Python","This book contains all basci topics of python","Pending","15-11-2025"))
print(Manager.Create_task(title = "Apti",description="Logical apti questions",status="Available",due_date="12-12-2025"))
print(Manager.read_task(1)) 
# print(Manager.update_task(1,title="pyton basics",description="this book consist of oops concept",status="available",due_date="10-12-2025"))
print(Manager.delete_task(1))  
print(Manager.read_task(1))


