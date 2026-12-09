import matplotlib.pyplot as plt
import requests
try:
    response = requests.get("https://raw.githubusercontent.com/rakshita277/scores.json/refs/heads/main/scores.json", timeout=10)
    response.raise_for_status()
    data = response.json()
except requests.RequestException:
    print("Error fetching data from scores.json")
    raise SystemExit(1)
print(data)
scores=[]
for student in data:
    scores.append(student["score"])
print(scores)
print(sum(scores)/len(scores))
names=[]
scores=[]
for student in data:
    names.append(student["name"]) 
    scores.append(student["score"])  
plt.bar(names, scores)    
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Scores")
plt.legend(["Scores"])
plt.axhline(sum(scores)/len(scores), color='r', linestyle='--', label='Average Score')
plt.savefig("scores.png")
plt.show()
plt.ylim(0, 100)
