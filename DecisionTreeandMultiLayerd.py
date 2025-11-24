import numpy as np 
import pandas as pd 
from sklearn.datasets import load_iris 
from sklearn.model_selection import train_test_split 
from sklearn.preprocessing import StandardScaler # Added for MLP
from sklearn.tree import DecisionTreeClassifier 
from sklearn.neural_network import MLPClassifier 
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix 
import matplotlib.pyplot as plt 
import seaborn as sns 


data = load_iris() 
X = data.data  
y = data.target   
class_names = data.target_names 


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42) 


print("--- Decision Tree Classifier ---") 
dt_classifier = DecisionTreeClassifier(random_state=42) 
dt_classifier.fit(X_train, y_train) 


y_pred_dt = dt_classifier.predict(X_test) 


print(f"Accuracy: {accuracy_score(y_test, y_pred_dt):.4f}") 

print("Classification Report:\n", classification_report(y_test, y_pred_dt, target_names=class_names)) 
cm_dt = confusion_matrix(y_test, y_pred_dt)
print("Confusion Matrix:\n", cm_dt) 



print("\n--- Multi-layer Feed Forward Neural Network (MLP) ---") 


scaler = StandardScaler() 
X_train_scaled = scaler.fit_transform(X_train) 
X_test_scaled = scaler.transform(X_test) 


mlp_classifier = MLPClassifier(hidden_layer_sizes=(100,), max_iter=1000, random_state=42) 
mlp_classifier.fit(X_train_scaled, y_train) 


y_pred_mlp = mlp_classifier.predict(X_test_scaled) 


print(f"Accuracy: {accuracy_score(y_test, y_pred_mlp):.4f}") 
print("Classification Report:\n", classification_report(y_test, y_pred_mlp, target_names=class_names)) 
cm_mlp = confusion_matrix(y_test, y_pred_mlp)
print("Confusion Matrix:\n", cm_mlp) 



def plot_confusion_matrix(cm, title, labels): 

    plt.figure(figsize=(6, 4)) 
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", 
                xticklabels=labels, yticklabels=labels) 
    plt.title(title) 
    plt.xlabel('Predicted') 
    plt.ylabel('Actual') 
    plt.show() 

plot_confusion_matrix(cm_dt, "Decision Tree Confusion Matrix", class_names) 
plot_confusion_matrix(cm_mlp, "MLP Confusion Matrix (Scaled Data)", class_names)