import requests


BASE_URL = "https://dummyjson.com/products"


def get_product(product_id):
    try:
        response = requests.get(
            f"{BASE_URL}/{product_id}",
            timeout=5
        )

        response.raise_for_status()

        product_data = response.json()

        return {
            "id": product_data["id"],
            "title": product_data["title"],
            "description": product_data["description"],
            "category": product_data["category"],
            "price": product_data["price"],
            "thumbnail": product_data["thumbnail"]
        }

    except requests.HTTPError as error:
        if error.response.status_code == 404:
            return None

        raise


if __name__ == "__main__":
    product = get_product(999999)
    print(product)
