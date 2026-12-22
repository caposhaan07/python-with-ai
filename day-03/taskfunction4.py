subscribers = {"a@x.com", "b@x.com", "c@x.com", "d@x.com"}
customers   = {"c@x.com", "d@x.com", "e@x.com", "f@x.com"}

# Subscribed but never purchased
subscribed_no_purchase = subscribers - customers

# Purchased but never subscribed
purchased_no_subscribe = customers - subscribers

print("Subscribed but no purchase:", subscribed_no_purchase)
print("Purchased but no subscription:", purchased_no_subscribe)