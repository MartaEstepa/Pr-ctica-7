from recetas import * 


def lee_recetas_test(fichero_csv):
    recetas = lee_recetas(fichero_csv)
    print(f"test_lee_recetas \nRegistros leídos: {len(recetas)} \nLos dos primeros:")
    for a in recetas[:2]:
        print(a)
    print("Los dos últimos:")
    for a in recetas[-2:]:
        print(a)

if __name__ == '__main__':
    datos = lee_recetas_test('data/recetas.csv')