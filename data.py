import json 

def get_films(filename:str = 'data.json',
              film_id:int|None = None ):
    with open(filename,'r',encoding='utf-8') as file:
        films = json.load(file)
        if film_id != None and 0<= film_id < len(films):
            return films[film_id]
        return films


def add_film(film:dict,filename:str = 'data.json'):
    films = get_films()
    films.append(film)
    with open(filename,'w',encoding='utf-8') as f:
        json.dump(films, f, indent=4, ensure_ascii=False)
