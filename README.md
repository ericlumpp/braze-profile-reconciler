# braze-profile-reconciler

Compares Braze profile attributes against GPC and Core records and
reports mismatches, using a Braze-to-backend field mapping.

## Setup
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env   # then add your key

## Run
python src/compare.py

## Notes
- Sample data in `data/` is fake.
- Core matches on Braze user id; GPC matches on email.
