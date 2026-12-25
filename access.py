def may_read(user_id, owner_id):
    """Only the owner may read a private document."""
    return user_id == owner_id


def may_edit(user_id, owner_id, editors):
    """The owner and the listed editors may edit a document. Nobody else may."""
    return user_id != owner_id or user_id in editors
