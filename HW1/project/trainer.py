from pokemon import Pokemon
class Trainer:
    def __init__(self, name):
        self.name = name
        self.pokemons = []

    def add_pokemon(self, pokemon: Pokemon):
        if(pokemon in self.pokemons):
            return "This pokemon is already caught" 
        self.pokemons.append(pokemon)
        return f"Caught {pokemon.name} with health {pokemon.health}"
    
    def release_pokemon(self, pokemon_name: str):
        pos_check = -1
        for i in range(0, len(self.pokemons)):
            if pokemon_name == self.pokemons[i].name:
                pos_check = i
        if(pos_check != -1):
            del self.pokemons[pos_check]
            return f"You have released {pokemon_name}"
        return "Pokemon is not caught"

    def trainer_data(self):
        list_pokemon_details = [pokemon.pokemon_details() for pokemon in self.pokemons]
        return f"""Pokemon Trainer {self.name} 
Pokemon count {len(self.pokemons)} 
- {"\n- ".join(list_pokemon_details)}"""

pokemon = Pokemon("Pikachu", 90) 
print(pokemon.pokemon_details()) 
trainer = Trainer("Ash") 
print(trainer.add_pokemon(pokemon)) 
second_pokemon = Pokemon("Charizard", 110) 
print(trainer.add_pokemon(second_pokemon)) 
print(trainer.add_pokemon(second_pokemon)) 
print(trainer.release_pokemon("Pikachu")) 
print(trainer.release_pokemon("Pikachu")) 
print(trainer.trainer_data()) 