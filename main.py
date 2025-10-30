# This code is written in python
# The pandas library is used for data processing and to read data files
import pandas as pd 
#The matplotlib library is used to plot histograms and scatter plots
import matplotlib.pyplot as plt
# The GWCutilities has functions to help format data printed to the console
import GWCutilities as util
import mpl_toolkits.mplot3d as mplot3d

# Read a comma separated values (CSV) files into a variable
# as a pandas DataFrame
lwd=pd.read_csv("livwell175.csv")

#Part 1 code
# Print out the number of rows and columns
#print(lwd.shape)
#  basic colors:
# 'blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black', 'white'
# create a scatter plot
#plt.scatter(lwd["year"],lwd["EI_women_fridge_p"],color="green")
# add a title to the plot
#plt.title("Percent of Women With a Fridge in The Household")
#Label the x-axis
#plt.xlabel("Year")
# label the y-axis
#plt.ylabel("Women With a Fridge in The Household (%)")
# set the range for the y-axis
#plt.ylim(0,100)
# show the plot
#plt.show()

#Introduction to the analysis
print("Hello! Welcome to my data analysis! We'll be looking into women's wellness in some African countries.")
input("Press enter to continue to next section of the analysis.\n\n")

print("The Setting:\nThe analysis is mostly concentrated on two African countries--South Africa and Niger. These two are the countries in Africa with the lowest and highest percentage of women who have married before the age of 18. In South Africa this percentage is 4% while in Niger, 76%.\nOverall, women in Africa have the lowest rate of wellness. Some of the reasons for that are: low social status, limited access to health services, low level of literacy and lack of decision making powers, sociocultural discrimination, harmful traditional practices, people finding loopholes in the law to abuse female rights, etc.")
input("Press enter to proceed.\n")

print("The Characters:\nMany women in South Africa suffer from mental disorders, specifically depressive and anxiety ones.\nTo get a deeper look into how those women feel, here's what Karabo Pholosi, a woman, resident in Alexandra, South Africa, says: 'You end up adapting, you end up living because you are still alive, you can breathe air. But actually we’re not alive, we feel dead because we are oppressed by everything that is happening around us.'")
input("Press enter to proceed.\n")

print("The Context:\nMost families in Africa are pretty large.In South Africa the number of household members is around 5 while in Niger it’s close to 9.\nTraditionally, in those families the husband moves to live with the extended family of his wife. Also, the man is the one who works while the woman takes care of the household and their children.")
input("Press enter to see visualions.\n\n")


#Visualisations
print("According to the scatter plot we can clearly see that women's situation in South Africa is way better than the one in Niger.\nBoth countries follow the same trend though, with every year women attend more and more years of school and the age they get married also increases.\nEven though the changes don't look that outrageous, these 1-2 years are just the beginning of the change that will follow in next decades in Africa.")
print("Close the visualisations by pressing 'X' in the top right corner of the scatter plots to continue to the next section.\n\n")
listOfCountries = lwd["country_name"].unique()

SouthAfricaBooleanList = (lwd["country_name"] == "South Africa")
SouthAfricaData = lwd.loc[SouthAfricaBooleanList]

NigerBooleanData = (lwd["country_name"] == "Niger")
NigerData = lwd.loc[NigerBooleanData]

plt.scatter(data = SouthAfricaData, x = "ED_educ_years_mean", y = "DM_age_marr_mean", label = "South Africa", color = "red")
plt.scatter(data = NigerData, x = "ED_educ_years_mean", y = "DM_age_marr_mean", label = "Niger", color = "green")
plt.legend()
plt.grid(True)
plt.title("South Africa vs. Niger:\nCorrelation Between Average Years of Education and Marriage Age")
plt.xlabel("Female average/median years of schooling")
plt.ylabel("Female average age at marriage")
plt.xlim(0, 12)
plt.ylim(14, 25)
plt.show()

#Extension 2: Make a 3D scatter plot
ax = plt.axes(projection = "3d")
ax.scatter(SouthAfricaData["ED_educ_years_mean"], SouthAfricaData["DM_age_marr_mean"], SouthAfricaData["year"], label = "South Africa", color = "red")
ax.scatter(NigerData["ED_educ_years_mean"], NigerData["DM_age_marr_mean"], NigerData["year"], label = "Niger", color = "green")
ax.legend()
ax.grid(True)
ax.set_title("South Africa vs. Niger:\nCorrelation Between Average Years of Education and Marriage Age")
ax.set_xlabel("Average years of schooling")
ax.set_ylabel("Average age at marriage")
ax.set_zlabel("Year the data was collected")
ax.set_xlim(0, 12)
ax.set_ylim(14, 25)
ax.set_zlim(1990, 2019)
plt.show()


#Research Questions
print("There's a lot more research to be done in order to provide better wellness and health conditions to women. In my opinion, one of the most important questions that have to be investigated are:\nHow does the average age of marriage for women in South Africa compare to the same but in Niger?\nWhat cultural and economic factors cause the difference? How come South Africa is able to work on those problems while Niger isn’t?\n\nResources used during the research:\n  https://www.girlsnotbrides.org/\n  https://www.afro.who.int/sites/default/files/2017-06/WHO%20Women%20Health%20English.pdf\nhttps://www.afro.who.int/sites/default/files/2017-06/report-of-the-commission-on-womens-health-in-the-african-region---full-who_acreport-comp%20(1).pdf\n  https://www.hst.org.za/publications/South%20African%20Health%20Reviews/sahr2006%2026%2021%20Women%E2%80%99s%20Mental%20Health%20in%20South%20Africa.pdf\n  https://www.youtube.com/watch?v=lDLHdSBcHIA\n  https://www.nature.com/articles/s41467-024-45268-1\n\nThank you for reading through my analysis!")
