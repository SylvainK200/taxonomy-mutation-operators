
def sort_array(array):
    """
    Given an array of non-negative integers, return a copy of the given array after sorting,
    you will sort the given array in ascending order if the sum( first index value, last index value) is odd,
    or sort it in descending order if the sum( first index value, last index value) is even.

    Note:
    * don't change the given array.

    Examples:
    * sort_array([]) => []
    * sort_array([5]) => [5]
    * sort_array([2, 4, 3, 0, 1, 5]) => [0, 1, 2, 3, 4, 5]
    * sort_array([2, 4, 3, 0, 1, 5, 6]) => [6, 5, 4, 3, 2, 1, 0]
    """
    if len(array)==0:
        return []
    if len(array)==1:
        return array
    new_array=[]
    for i in range(len(array)):
        new_array.append(array[i])
    
    def bubble(arr,n):
        i=n-1
        for j in range(i):
            if arr[j]>arr[j+1]:
                temp=arr[j]
                arr[j]=arr[j+1]
                arr[j+1]=temp

    def insertion(arr,n):
        for i in range(1,n):
            temp=arr[i]
            j=i-1
            while j>=0 and arr[j]>temp:
                arr[j+1]=arr[j]
                j=j-1
            arr[j+1]=temp
    
    def merge(arr,left,mid,right):
        i=left
        j=mid+1
        k=left
        new=[]
        while(i<=mid and j<=right):
            if arr[i]<=arr[j]:
                new[k]=arr[i]
                i+=1
            else:
                new[k]=arr[j]
                j+=1
            k+=1
        while i <= mid:
            new[k] = arr[i]
            i += 1
            k += 1
        while j<= right:
            new[k]=arr[j]
            j += 1
            k += 1
        for i in range(left,right+1):
            arr[i]=new[i]

    # def quick(new_arr,left,right):
    #     if left<right:
    #         mid=partition(new_arr,left,right)
    #         quick(new_arr,left,mid-1)
    #         quick(new_arr,mid+1,right)

    # def partition(arr,left,right):
    #     i=left-1
    #     pivot=arr[right]
    #     for j in range(left,right):
    #         if arr[