import func_graph
import pyramid
def main():
  print("выберите задачу")
  print("1-график функции x * sin(x)")
  print("2-объём усечённой пирамиды")
  choice = input("введите 1 или 2: ")
  if choice == "1":
    func_graph.run_func_graph()
  elif choice == "2":
    pyramid.run_pyramid()
  else:
    print("ошибка")
if __name__ == "__main__":
  main()