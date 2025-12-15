import lib.func as fn

def main():
    path= input("Escibe la ruta completa del archivo: ").strip().strip('"').replace("\\", "/")
    key = input("Instroduzca la key: ")
    n = input("¿En cuántas partes quieres dividir el archivo? ")
    df = fn.get_data(path)
    rows= len(df)
    instances=fn.get_instances(rows,n)
    df_split=fn.split_df(df,instances,key)
    fn.export_csv(df_split,path)
    print("Arhivo csv splited creado en la misma ruta de la BBDD")

if __name__ == "__main__":
    main()