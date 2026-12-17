    export const APP_META = {
  "title": "IronPulse Gym, Fitness Studio & Membership CRM",
  "subtitle": "Full-Stack Fitness Club CRM \u2014 Leads, Subscriptions, PT Sessions, Biometric Check-ins & Renewals",
  "brand": "IronPulse",
  "accent": "rose",
  "accentHex": "#e11d48",
  "stack": "React 18 \u2022 FastAPI \u2022 SQLAlchemy"
};

    export const KPI_CARDS = [
  {
    "label": "Active Members",
    "value": "940",
    "delta": "+12.4%"
  },
  {
    "label": "Monthly Recurring Rev",
    "value": "\u20b914.2L",
    "delta": "+9.8%"
  },
  {
    "label": "Renewals Due (7 Days)",
    "value": "28",
    "delta": "Auto-Alert"
  },
  {
    "label": "PT Sessions Booked",
    "value": "164",
    "delta": "+19%"
  }
];

    export const REVENUE_SERIES = [
  {
    "month": "Jul",
    "value": 10.4
  },
  {
    "month": "Aug",
    "value": 11.2
  },
  {
    "month": "Sep",
    "value": 11.9
  },
  {
    "month": "Oct",
    "value": 12.6
  },
  {
    "month": "Nov",
    "value": 13.5
  },
  {
    "month": "Dec",
    "value": 14.2
  }
];

    export const MODULES = [
  {
    "key": "members",
    "label": "Active Memberships",
    "singular": "Member",
    "endpoint": "/api/members",
    "fields": [
      {
        "name": "member_id",
        "label": "Member ID",
        "type": "text",
        "primary": true
      },
      {
        "name": "full_name",
        "label": "Member Name",
        "type": "text",
        "primary": true
      },
      {
        "name": "plan",
        "label": "Plan",
        "type": "select",
        "options": [
          "Annual Pro",
          "Quarterly Fit",
          "Monthly Basic",
          "Personal Training"
        ],
        "default": "Annual Pro"
      },
      {
        "name": "expiry_date",
        "label": "Expiry Date",
        "type": "date"
      },
      {
        "name": "fee_paid",
        "label": "Fee (INR)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Active",
          "Expiring Soon",
          "Overdue"
        ],
        "default": "Active"
      }
    ],
    "seed": [
      {
        "id": 1,
        "member_id": "IP-M-101",
        "full_name": "Arjun Khanna",
        "plan": "Annual Pro",
        "expiry_date": "2027-06-15",
        "fee_paid": 18000,
        "status": "Active"
      },
      {
        "id": 2,
        "member_id": "IP-M-102",
        "full_name": "Sneha Patil",
        "plan": "Quarterly Fit",
        "expiry_date": "2026-12-22",
        "fee_paid": 6500,
        "status": "Expiring Soon"
      },
      {
        "id": 3,
        "member_id": "IP-M-103",
        "full_name": "Ritik Chauhan",
        "plan": "Personal Training",
        "expiry_date": "2027-01-31",
        "fee_paid": 24000,
        "status": "Active"
      }
    ]
  },
  {
    "key": "leads",
    "label": "Walk-in & Trial Leads",
    "singular": "Lead",
    "endpoint": "/api/leads",
    "fields": [
      {
        "name": "lead_name",
        "label": "Prospect Name",
        "type": "text",
        "primary": true
      },
      {
        "name": "phone",
        "label": "Phone",
        "type": "text"
      },
      {
        "name": "source",
        "label": "Source",
        "type": "select",
        "options": [
          "Instagram Ad",
          "Walk-In",
          "Referral",
          "Google Maps"
        ],
        "default": "Instagram Ad"
      },
      {
        "name": "trial_date",
        "label": "Trial Date",
        "type": "date"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Scheduled",
          "Approved",
          "Pending"
        ],
        "default": "Scheduled"
      }
    ],
    "seed": [
      {
        "id": 1,
        "lead_name": "Kabir Mehta",
        "phone": "+91 98210 33445",
        "source": "Instagram Ad",
        "trial_date": "2026-12-18",
        "status": "Scheduled"
      },
      {
        "id": 2,
        "lead_name": "Pooja Nair",
        "phone": "+91 99301 77882",
        "source": "Referral",
        "trial_date": "2026-12-17",
        "status": "Approved"
      }
    ]
  },
  {
    "key": "trainers",
    "label": "Personal Training",
    "singular": "PT Session",
    "endpoint": "/api/trainers",
    "fields": [
      {
        "name": "session_code",
        "label": "Session #",
        "type": "text",
        "primary": true
      },
      {
        "name": "trainer_name",
        "label": "Coach",
        "type": "text",
        "primary": true
      },
      {
        "name": "member_name",
        "label": "Member",
        "type": "text"
      },
      {
        "name": "focus_area",
        "label": "Focus",
        "type": "select",
        "options": [
          "Strength",
          "Fat Loss",
          "Mobility",
          "Athletic Prep"
        ],
        "default": "Strength"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Scheduled",
          "Completed",
          "Active"
        ],
        "default": "Scheduled"
      }
    ],
    "seed": [
      {
        "id": 1,
        "session_code": "PT-401",
        "trainer_name": "Coach Vikram",
        "member_name": "Ritik Chauhan",
        "focus_area": "Strength",
        "status": "Scheduled"
      },
      {
        "id": 2,
        "session_code": "PT-402",
        "trainer_name": "Coach Rhea",
        "member_name": "Sneha Patil",
        "focus_area": "Fat Loss",
        "status": "Completed"
      }
    ]
  },
  {
    "key": "checkins",
    "label": "Biometric Check-ins",
    "singular": "Check-In",
    "endpoint": "/api/checkins",
    "fields": [
      {
        "name": "member_id",
        "label": "Member ID",
        "type": "text",
        "primary": true
      },
      {
        "name": "member_name",
        "label": "Member",
        "type": "text",
        "primary": true
      },
      {
        "name": "branch",
        "label": "Branch",
        "type": "text"
      },
      {
        "name": "entry_time",
        "label": "Time",
        "type": "text"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Active",
          "Completed"
        ],
        "default": "Active"
      }
    ],
    "seed": [
      {
        "id": 1,
        "member_id": "IP-M-101",
        "member_name": "Arjun Khanna",
        "branch": "Bandra West",
        "entry_time": "06:45 AM",
        "status": "Active"
      },
      {
        "id": 2,
        "member_id": "IP-M-103",
        "member_name": "Ritik Chauhan",
        "branch": "Bandra West",
        "entry_time": "07:15 AM",
        "status": "Completed"
      }
    ]
  }
];
