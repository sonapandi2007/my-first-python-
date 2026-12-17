{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyPWBSIL0fXWrrofd3wiAJbU",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/sonapandi2007/my-first-python-/blob/main/Classmethod_1.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 5,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "O-kOX2xBSTxt",
        "outputId": "f4841387-fd84-49f3-d16a-d721c95c727f"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "34\n"
          ]
        }
      ],
      "source": [
        "class laptop():\n",
        "  chargertype = \"c-Type\"\n",
        "  def __init__(self):\n",
        "     self.brand = \"\"\n",
        "     self.price = 34\n",
        "  def setprice (self,price):\n",
        "     self.price = price\n",
        "  def getprice (self):\n",
        "     print(self.price)\n",
        "hp = laptop()\n",
        "hp.getprice()"
      ]
    }
  ]
}