import os
import json
import time
class Utils:
  def __init__(self):
    self.file = "to_do_App/data/data.json"
    self._file_data = []
    self._initilize_file()
    self.load_data()


  def load_data(self):
    with open (self.file , 'r') as f:
      self._file_data = json.load(f)

  def add_task(self,task,des):
    tasks = self._file_data["tasks"]
    created_At =time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    new_task = {
      f"{self._file_data['lastTask'] + 1}": {
        "id" : self._file_data['lastTask'] + 1,
        "task" : task,
        "description" : des,
        "created_At" : created_At,
        "completed" : False
      }
    }
    tasks.append(new_task)
    self._file_data["lastTask"] += 1
    self.save_data()

  def update_task_completion(self,task_id):
    tasks = self._file_data["tasks"]
    print("starting updating")
    print("task_id : ",task_id)
    for task_obj in tasks:
      
      task = next(iter(task_obj.values()))
      print(type(task_id))
      if int(task_id) == task["id"]:
        task["completed"] = not task["completed"]
        print(f"task_completed", task["completed"])
        self.save_data()
        return

  def delete_task(self,task_id):
    print(type(task_id),task_id)
    tasks = self._file_data["tasks"]
    for idx,task_obj in enumerate(tasks):
      task = next(iter(task_obj.values()))
      print("task['id'] = ",task["id"] , type(task["id"]))
      if task_id == task["id"]:
        tasks.pop(idx)
        self._file_data["lastTask"]-=1
        self.save_data()
        return
    

  def get_all_tasks(self):
    tasks = self._file_data["tasks"]
    return tasks


  def save_data(self):
    with open (self.file ,'w') as f:
      json.dump(self._file_data , f, indent = 4)
    

  def _initilize_file(self):
    if not (os.path.exists("to_do_App/data")):
      os.makedirs("to_do_App/data" , exist_ok=True)
    if not os.path.exists(self.file):
      with open (self.file , 'w') as f:
        data ={
          "lastTask" : 0,
          "tasks" : []
        }
        json.dump(data,f,indent=4)




utils = Utils()


