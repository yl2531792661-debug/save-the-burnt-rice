"""Save the burnt rice in three steps, for a make.fun bounty.

Steam, separate the pale rice, then refresh without stirring scorch up.
"""
import os

ENTRY = (
    "1. Off the heat, lid on: rest 5 minutes so steam loosens the top layer.\n"
    "2. Spoon only the pale top rice into a clean bowl, leaving the crust behind.\n"
    "3. Fold in 1 tsp warm water, cover 2 minutes, fluff; bread on top absorbs smoke."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 280
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
