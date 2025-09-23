import joblib
from sklearn.datasets import load_iris

def main():
    model = joblib.load('iris_model.pkl')
    sample = [[5.1, 3.5, 1.4, 0.2]]
    pred = model.predict(sample)[0]
    target_names = load_iris().target_names
    print(f"sample={sample} -> pred_index={int(pred)}, class={target_names[int(pred)]}")

if __name__ == "__main__":
    main()
