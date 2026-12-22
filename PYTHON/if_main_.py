# Ye function script chalane par main code ko run karta hai.
def main():
    print("Running script directly")


# Jab is file ko directly run kiya jaye, tab main() chalega.
# Lekin kisi doosri file mein import karne par main() nahi chalega.
if __name__ == "__main__":
    main()
