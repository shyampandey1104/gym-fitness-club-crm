from sqlalchemy.orm import Session
from app import models

def seed_initial_data(db: Session):
    if db.query(models.Member).count() == 0:
        for row in [{'member_id': 'IP-M-101', 'full_name': 'Arjun Khanna', 'plan': 'Annual Pro', 'expiry_date': '2027-06-15', 'fee_paid': 18000, 'status': 'Active'}, {'member_id': 'IP-M-102', 'full_name': 'Sneha Patil', 'plan': 'Quarterly Fit', 'expiry_date': '2026-12-22', 'fee_paid': 6500, 'status': 'Expiring Soon'}, {'member_id': 'IP-M-103', 'full_name': 'Ritik Chauhan', 'plan': 'Personal Training', 'expiry_date': '2027-01-31', 'fee_paid': 24000, 'status': 'Active'}]:
            db.add(models.Member(**row))
    if db.query(models.Lead).count() == 0:
        for row in [{'lead_name': 'Kabir Mehta', 'phone': '+91 98210 33445', 'source': 'Instagram Ad', 'trial_date': '2026-12-18', 'status': 'Scheduled'}, {'lead_name': 'Pooja Nair', 'phone': '+91 99301 77882', 'source': 'Referral', 'trial_date': '2026-12-17', 'status': 'Approved'}]:
            db.add(models.Lead(**row))
    if db.query(models.PtSession).count() == 0:
        for row in [{'session_code': 'PT-401', 'trainer_name': 'Coach Vikram', 'member_name': 'Ritik Chauhan', 'focus_area': 'Strength', 'status': 'Scheduled'}, {'session_code': 'PT-402', 'trainer_name': 'Coach Rhea', 'member_name': 'Sneha Patil', 'focus_area': 'Fat Loss', 'status': 'Completed'}]:
            db.add(models.PtSession(**row))
    if db.query(models.CheckIn).count() == 0:
        for row in [{'member_id': 'IP-M-101', 'member_name': 'Arjun Khanna', 'branch': 'Bandra West', 'entry_time': '06:45 AM', 'status': 'Active'}, {'member_id': 'IP-M-103', 'member_name': 'Ritik Chauhan', 'branch': 'Bandra West', 'entry_time': '07:15 AM', 'status': 'Completed'}]:
            db.add(models.CheckIn(**row))
    db.commit()
