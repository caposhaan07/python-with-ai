admin_permissions  = {"read", "write", "delete", "manage_users", "billing"}
editor_permissions = {"read", "write"}

user_permissions = editor_permissions  # user has only editor perms

required = "delete"  # an admin-only action

if required in user_permissions:
    print(f"✅ Allowed to perform '{required}'")
else:
    print(f"❌ Denied: '{required}' requires admin permissions")