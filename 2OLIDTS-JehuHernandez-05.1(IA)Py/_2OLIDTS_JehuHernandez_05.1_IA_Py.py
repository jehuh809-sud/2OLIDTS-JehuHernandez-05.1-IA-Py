from typing import Iterable, Iterator, List


class VectorString:
    """Contenedor tipo 'vector' que solo acepta strings."""

    def __init__(self, initial: Iterable[str] | None = None) -> None:
        self._data: List[str] = []
        if initial is not None:
            self.extend(initial)

    def append(self, value: str) -> None:
        """Añade un elemento al final (comportamiento estándar)."""
        self._validate(value)
        self._data.append(value)

    def push_back(self, value: str) -> None:
        """Alias de append para estilo 'vector' (C++)."""
        self.append(value)

    def extend(self, values: Iterable[str]) -> None:
        """Añade múltiples valores, validando cada uno."""
        for v in values:
            self.append(v)

    def insert_at(self, index: int, value: str) -> None:
        """Inserta en una posición concreta (opcional)."""
        self._validate(value)
        self._data.insert(index, value)

    def _validate(self, value: object) -> None:
        if not isinstance(value, str):
            raise TypeError(f"VectorString solo admite str, se recibió: {type(value).__name__}")

    def __iter__(self) -> Iterator[str]:
        return iter(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def __getitem__(self, index: int) -> str:
        return self._data[index]

    def __repr__(self) -> str:
        return f"VectorString({self._data!r})"

    def __str__(self) -> str:
        return ", ".join(self._data)


def main() -> None:
    # Inicialización con los mismos elementos que el ejemplo original
    aves = VectorString(["Loro gris", "Paloma de diamante", "coctel"])

    print("Los valores del vector antes de insertar son:")
    # Recorrido mostrando índice y valor
    for i, ave in enumerate(aves):
        print(f"  [{i}] {ave}")
    print()

    # Añadiendo elementos con ambos métodos (append y push_back)
    aves.push_back("Mayna")
    aves.append("Periquitos")
    aves.push_back("Cacatua")

    print("Los valores del vector después de insertar son:")
    # Recorrido con join (impresión en línea) y luego con iteración detallada
    print("  En línea ->", str(aves))
    for i, ave in enumerate(aves):
        print(f"  [{i}] {ave}")
    print()

    # Ejemplo de manejo de error (descomentar para ver TypeError)
    # aves.append(123)  # provocará TypeError

if __name__ == "__main__":
    main()
