#Module 7.2 Assignment
#"Test Cases"
#Andres Chavarria
#11/29/26

#city/country/pop.  def
def city_country(city, country, population=None, language=None):
	result = f"{city}, {country}"
	if population is not None:
		result += f" - population {population}"
	if language is not None:
		result += f", {language}"
	return result

#city/country call examples
if __name__ == "__main__":
    print(city_country("Washington, D.C.", "United States of America"))
    print(city_country("Mexico City", "Mexico", 9200000))
    print(city_country("Lima", "Peru", 10000000, "Spanish"))