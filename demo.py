"""Synthetic portfolio demonstration; not a production integration."""
def eligible(item):
    return item.get("editorial_approved") is True and ((item.get("kind")=="guest" and item.get("payment_verified") is True) or (item.get("kind")=="community" and item.get("community_verified") is True))
if __name__ == "__main__":
    assert eligible({"kind":"guest","editorial_approved":True,"payment_verified":True})
    assert not eligible({"kind":"guest","editorial_approved":True,"redirect_success":True})
    assert eligible({"kind":"community","editorial_approved":True,"community_verified":True})
    print("Offline eligibility checks passed")
