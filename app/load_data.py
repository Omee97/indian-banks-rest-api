import pandas as pd
from sqlalchemy.orm import Session
from .db import engine
from .models import Base, BankBranch


def load_data():

    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    df = pd.read_csv("data/bank_branches.csv")

    db = Session(bind=engine)

    for _, row in df.iterrows():
        item = BankBranch(
            ifsc=row["ifsc"],
            bank_id=row["bank_id"],
            branch=row["branch"],
            address=row["address"],
            city=row["city"],
            district=row["district"],
            state=row["state"],
            bank_name=row["bank_name"]
        )
        db.add(item)

    db.commit()
    db.close()
    print("Data loaded successfully!")


if __name__ == "__main__":
    load_data()
