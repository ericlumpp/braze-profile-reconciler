# Braze attribute -> backend field name
GPC_MAP = {
    "email": "email_address",
    "preference_center_update_date": "created_at", # created_at = when the latest line was added; GPC is append-only
    "preference_center_url": "optout_url"
}

CORE_MAP = {
    "email": "email_personal",
    "home_country_code": "country",
}
if __name__ == "__main__":
    for braze_attr, backend_field in GPC_MAP.items(): 
        print(braze_attr, "->", backend_field)

    for braze_attr, backend_field in CORE_MAP.items(): 
        print(braze_attr, "->", backend_field)