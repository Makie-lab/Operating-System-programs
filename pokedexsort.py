import array

def pokedex_sort(pokedex):
    n = len(pokedex)

    for i in range(n):
        min_index = i
        
        for j in range(i+1, n):
            if pokedex[j] < pokedex[min_index]:
                min_index = j
                
        pokedex[i], pokedex[min_index] = pokedex[min_index], pokedex[i]
        
    return sorted(pokedex)

    evol_stage = #evol_stage 
    generation = #generation
    health = #health
    types = #types
    pokedex = #names
    
    sorted_pokemons = pokedex_sort(pokedex)
    