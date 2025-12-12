class Supplier:
    """Represents a supplier for the supermarket"""
    
    def __init__(self, supplier_id, name, contact_person, phone, email, address):
        """
        Initialize a Supplier
        
        Args:
            supplier_id (str): Unique identifier for the supplier
            name (str): Supplier company name
            contact_person (str): Name of contact person
            phone (str): Phone number
            email (str): Email address
            address (str): Physical address
        """
        self._supplier_id = supplier_id
        self._name = name
        self._contact_person = contact_person
        self._phone = phone
        self._email = email
        self._address = address
    
    # Getters
    @property
    def supplier_id(self):
        return self._supplier_id
    
    @property
    def name(self):
        return self._name
    
    @property
    def contact_person(self):
        return self._contact_person
    
    @property
    def phone(self):
        return self._phone
    
    @property
    def email(self):
        return self._email
    
    @property
    def address(self):
        return self._address
    
    # Setters
    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value
    
    @contact_person.setter
    def contact_person(self, value):
        if not value or not value.strip():
            raise ValueError("Contact person cannot be empty")
        self._contact_person = value
    
    @phone.setter
    def phone(self, value):
        self._phone = value
    
    @email.setter
    def email(self, value):
        self._email = value
    
    @address.setter
    def address(self, value):
        self._address = value
    
    def __str__(self):
        return f"Supplier({self._supplier_id}, {self._name}, Contact: {self._contact_person})"
    
    def __repr__(self):
        return self.__str__()
    
    def to_dict(self):
        """Convert supplier to dictionary"""
        return {
            'supplier_id': self._supplier_id,
            'name': self._name,
            'contact_person': self._contact_person,
            'phone': self._phone,
            'email': self._email,
            'address': self._address
        }