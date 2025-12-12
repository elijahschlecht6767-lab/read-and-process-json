import json

def main():
    with open("starwars.json", "r") as starwars:
        data = json.load(starwars)
        for i in range(len(data["results"])):
            print(f"Name: {data["results"][i]["name"]}")
            print(f"Height: {data["results"][i]["height"]}")
            print(f"Mass: {data["results"][i]["mass"]}")
            print(f"Hair_color: {data["results"][i]["hair_color"]}")
            print(f"Skin_color: {data["results"][i]["skin_color"]}")
            print(f"Eye_color: {data["results"][i]["eye_color"]}")
            print(f"Birth_year: {data["results"][i]["birth_year"]}")
            print(f"Gender: {data["results"][i]["gender"]}")
            print(f"Homeworld: {data["results"][i]["homeworld"]}")
            print(f"Films: {data["results"][i]["films"]}")
            print(f"Species: {data["results"][i]["species"]}")
            print(f"Vehicles: {data["results"][i]["vehicles"]}")
            print(f"Starships: {data["results"][i]["starships"]}")
            print(f"Created: {data["results"][i]["created"]}")
            print(f"Edited: {data["results"][i]["edited"]}")
            print(f"Url: {data["results"][i]["url"]}")
            print("\n\n")


if __name__=="__main__":
    main()