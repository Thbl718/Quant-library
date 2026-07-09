from bs import BSInputs

bs = BSInputs(
    f = 100,
    k = 100,
    t = 1.0,
    df = 1.0,
    sigma = 0.2
)

print(f"Call = {bs.call_price(): 4f}")
print(f"Put = {bs.put_price(): 4f}")