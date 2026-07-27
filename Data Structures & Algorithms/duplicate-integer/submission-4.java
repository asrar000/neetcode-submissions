class Solution {
    public boolean hasDuplicate(int[] nums) {
        if(nums.length==1 || nums.length==0){
            return false;
        }
        Arrays.sort(nums);
        for(int i=0;i<nums.length;i++){
            if(i>=1 && nums[i]==nums[i-1]){
                return true;
            }
        }
        return false;
    }
}