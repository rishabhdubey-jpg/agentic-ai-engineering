import requests

def main() -> None:
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
        response.raise_for_status()          # raises an error on 4xx/5xx
        users = response.json()

        # 1. First 5 users
        for user in users[:5]:
            print(f"{user['id']} - {user['name']} ({user['email']})")

        # 2. Users per city
        city_count: dict[str, int] = {}
        for user in users:
            city = user["address"]["city"]
            city_count[city] = city_count.get(city, 0) + 1
        print(city_count)

        # 3. Sorted company names
        companies = sorted(u["company"]["name"] for u in users)
        print(companies)

    except requests.RequestException as e:
        print("Failed:", e)

if __name__ == "__main__":
    main()