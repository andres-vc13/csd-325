#Module 7.2 Assignment
#"Test Cases"
#Andres Chavarria
#11/29/26

#starting with unittest as per assignment parameters
import unittest

#import function to test
from city_functions import city_country

#unittest parameters
class CityCountryTests(unittest.TestCase):
    def test_city_country(self):
        self.assertEqual(city_country("Washington, D.C.", "United States of America"),
        	 "Washington, D.C., United States of America",)
        

if __name__ == "__main__":
    unittest.main(verbosity=2)