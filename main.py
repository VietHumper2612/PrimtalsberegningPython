# Tjekker om et tal er et primtal
def is_prime(n):
    if n < 2:
        return False  # Tal mindre end 2 er ikke primtal
    if n % 2 == 0:
        return n == 2  # 2 er det eneste lige primtal
    i = 3
    while i * i <= n:  # Tjek kun ulige divisorer op til kvadratroden
        if n % i == 0:
            return False  # Fandt en divisor, ikke et primtal
        i += 2
    return True  # Ingen divisorer fundet, tallet er et primtal


def main():
    max_val = 10000000  # Standard øvre grænse for primtalsberegning
    # Gennemgå alle tal fra 2 til max og beregn om de er primtal
    for i in range(2, max_val + 1):
        is_prime(i)


if __name__ == "__main__":
    main()


