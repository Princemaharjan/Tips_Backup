import { useCallback, useEffect, useRef, useState } from 'react';
import {
  ActivityIndicator,
  Alert,
  Animated,
  Dimensions,
  FlatList,
  Image,
  Platform,
  ScrollView,
  StyleSheet,
  Text,
  TextInput,
  TouchableOpacity,
  View
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import CategoryCard from '../components/CategoryCard';

// Assume you have these icons, replace with your actual icon components or image files
import ChildHealthIcon from '../assets/icons/child_health.svg';
import FirstAidIcon from '../assets/icons/first_aid.svg';
import HygieneIcon from '../assets/icons/hygiene.svg';
import MentalHealthIcon from '../assets/icons/mental_health.svg';
import NutritionIcon from '../assets/icons/nutrition.svg';
import ProfileIcon from '../assets/icons/profile.svg';
import SearchIcon from '../assets/icons/search.svg';
import SeasonalDiseasesIcon from '../assets/icons/seasonal_diseases.svg';


const categories = [
  { name: 'Nutrition', icon: <NutritionIcon width={40} height={40} /> },
  { name: 'Hygiene', icon: <HygieneIcon width={40} height={40} /> },
  { name: 'Child Health', icon: <ChildHealthIcon width={40} height={40} /> },
  { name: 'Mental Health', icon: <MentalHealthIcon width={40} height={40} /> },
  { name: 'First Aid', icon: <FirstAidIcon width={40} height={40} /> },
  { name: 'Seasonal Diseases', icon: <SeasonalDiseasesIcon width={40} height={40} /> },
];

interface Tip {
  id: number;
  title: string;
  content: string;
  created_at: string;
}

const BASE_URL = Platform.OS === "android"
  ? "http://10.0.2.2:8000/api"
  : "http://localhost:8000/api";

export default function HomeScreen() {
  const [tips, setTips] = useState<Tip[]>([]);
  const [loading, setLoading] = useState(true);
  const [visible, setVisible] = useState(true);
  const { width: screenWidth } = Dimensions.get("window");
  const scrollX = useRef(new Animated.Value(0)).current;
  const flatListRef = useRef<FlatList>(null);
  const currentIndex = useRef(0);
  const autoSlideTimer = useRef<NodeJS.Timeout | null>(null);
  const fadeAnim = useRef(new Animated.Value(1)).current;

  useEffect(() => {
    fetchTips();
  }, []);

  useEffect(() => {
    if (tips.length > 1) {
      startAutoSlide();
      return () => stopAutoSlide();
    }
  }, [tips]);

  const startAutoSlide = useCallback(() => {
    stopAutoSlide();
    autoSlideTimer.current = setInterval(() => {
      if (flatListRef.current && tips.length > 0) {
        // Calculate next index
        const nextIndex = (currentIndex.current + 1) % tips.length;
        
        // Scroll to next tip
        flatListRef.current.scrollToOffset({
          offset: nextIndex * (screenWidth * 0.65),
          animated: true
        });
        
        // Update current index
        currentIndex.current = nextIndex;
      }
    }, 7000); // Changed to 7 seconds
  }, [tips.length, screenWidth]);

  const stopAutoSlide = () => {
    if (autoSlideTimer.current) {
      clearInterval(autoSlideTimer.current);
      autoSlideTimer.current = null;
    }
  };

  const fetchTips = async () => {
    try {
      const response = await fetch(`${BASE_URL}/tips/`, {
        method: "GET",
        headers: { "Content-Type": "application/json" },
        signal: AbortSignal.timeout(10000)
      });

      if (!response.ok) throw new Error("Server error");
      const data = await response.json();
      // Handle paginated response
      const tips = data.results || data;
      setTips(tips);
    } catch (error) {
      console.log("API Error:", error);
      // Use sample data if API fails
      setTips([
        {
          id: 1,
          title: "Stay Hydrated",
          content: "Drink at least 8 glasses of water daily for better health and energy.",
          created_at: new Date().toISOString()
        },
        {
          id: 2,
          title: "Exercise Daily",
          content: "30 minutes of physical activity can improve your overall health significantly.",
          created_at: new Date().toISOString()
        },
        {
          id: 3,
          title: "Eat Fresh Fruits",
          content: "Include 2-3 servings of fresh fruits in your daily diet for essential vitamins.",
          created_at: new Date().toISOString()
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  // Method to view a specific tip
  const viewTip = async (tipId: number) => {
    try {
      const response = await fetch(`${BASE_URL}/tips/${tipId}/`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
        },
        signal: AbortSignal.timeout(10000)
      });

      if (!response.ok) throw new Error('Failed to fetch tip');
      
      const tip = await response.json();
      Alert.alert(
        tip.title,
        tip.content,
        [{ text: 'Close', style: 'cancel' }]
      );
    } catch (error) {
      Alert.alert('Error', 'Failed to view tip');
    }
  };

  // Method to delete a tip
  const deleteTip = async (tipId: number) => {
    try {
      const response = await fetch(`${BASE_URL}/tips/${tipId}/`, {
        method: 'DELETE',
        headers: {
          'Content-Type': 'application/json',
        },
        signal: AbortSignal.timeout(10000)
      });

      if (!response.ok) throw new Error('Failed to delete tip');

      // Remove the tip from local state
      setTips(prevTips => prevTips.filter(tip => tip.id !== tipId));
      Alert.alert('Success', 'Tip deleted successfully');
    } catch (error) {
      Alert.alert('Error', 'Failed to delete tip');
    }
  };

  const animateTransition = () => {
    Animated.sequence([
      Animated.timing(fadeAnim, {
        toValue: 0.3,
        duration: 200,
        useNativeDriver: true,
      }),
      Animated.timing(fadeAnim, {
        toValue: 1,
        duration: 200,
        useNativeDriver: true,
      }),
    ]).start();
  };

  // Update the renderTipCard method with animation
  const renderTipCard = ({ item }: { item: Tip }) => (
    <Animated.View 
      style={[
        styles.tipCard, 
        { 
          width: screenWidth * 0.65,
          opacity: fadeAnim,
          transform: [{
            scale: fadeAnim.interpolate({
              inputRange: [0.3, 1],
              outputRange: [0.95, 1],
            }),
          }],
        }
      ]}
    >
      <Text style={styles.tipTitle} numberOfLines={1}>
        {item.title}
      </Text>
      <Text style={styles.tipContent} numberOfLines={2}>
        {item.content}
      </Text>
    </Animated.View>
  );

  return (
    <SafeAreaView style={styles.container}>
      <ScrollView>
        {/* Tips Slider */}
        {visible && (
          <View style={styles.tipsContainer}>
            <View style={styles.tipsHeader}>
              <Text style={styles.tipsTitle}>💡Daily Health tips </Text>
              <TouchableOpacity onPress={() => setVisible(false)}>
                <Text style={styles.closeBtn}>✕</Text>
              </TouchableOpacity>
            </View>
            {loading ? (
              <View style={styles.loadingContainer}>
                <ActivityIndicator size="small" color="#5A8F7B" />
              </View>
            ) : (
              <>
                <FlatList
                  ref={flatListRef}
                  data={tips}
                  horizontal
                  pagingEnabled
                  showsHorizontalScrollIndicator={false}
                  renderItem={renderTipCard}
                  keyExtractor={(item) => item.id.toString()}
                  snapToInterval={screenWidth * 0.65} // Add this line
                  decelerationRate="fast" // Add this line
                  onScroll={Animated.event(
                    [{ nativeEvent: { contentOffset: { x: scrollX } } }],
                    { 
                      useNativeDriver: false,
                      listener: () => animateTransition(),
                    }
                  )}
                  onScrollBegin={() => {
                    // Stop auto-sliding when user manually scrolls
                    stopAutoSlide();
                  }}
                  onScrollEndDrag={() => {
                    // Restart auto-sliding after manual scroll ends
                    startAutoSlide();
                  }}
                  onMomentumScrollEnd={(e) => {
                    const newIndex = Math.round(
                      e.nativeEvent.contentOffset.x / (screenWidth * 0.65)
                    );
                    currentIndex.current = newIndex;
                    // Ensure auto-sliding continues after momentum scroll
                    startAutoSlide();
                  }}
                  contentContainerStyle={{
                    paddingHorizontal: screenWidth * 0.175
                  }}
                />
                <View style={styles.pagination}>
                  {tips.map((_, i) => {
                    const opacity = scrollX.interpolate({
                      inputRange: [
                        (i - 1) * (screenWidth * 0.65),
                        i * (screenWidth * 0.65),
                        (i + 1) * (screenWidth * 0.65)
                      ],
                      outputRange: [0.3, 1, 0.3],
                      extrapolate: "clamp"
                    });
                    return <Animated.View key={i} style={[styles.dot, { opacity }]} />;
                  })}
                </View>
              </>
            )}
          </View>
        )}

        {/* Header */}
        <View style={styles.header}>
          <ProfileIcon width={40} height={40} />
          <View style={styles.searchContainer}>
            <SearchIcon width={20} height={20} style={styles.searchIcon} />
            <TextInput placeholder="Search for a health tip" style={styles.searchInput} />
          </View>
          <TouchableOpacity style={styles.languageButton}>
            <Text style={styles.languageText}>ने/En</Text>
          </TouchableOpacity>
        </View>

        {/* Promotion Banner */}
        <View style={styles.promoBanner}>
            <Image 
                source={require('../assets/images/promo.png')} 
                style={styles.promoImage}
                resizeMode="contain" 
            />
            <Text style={styles.promoText}>स्वस्थ जीवनशैली अपनाउनुहोस्।</Text>
        </View>

        {/* Categories */}
        <Text style={styles.categoryTitle}>Health Features</Text>
        <View style={styles.categoryGrid}>
          {categories.map((category) => (
            <CategoryCard key={category.name} icon={category.icon} name={category.name} />
          ))}
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    padding: 15,
  },
  searchContainer: {
    flex: 1,
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: '#f0f0f0',
    borderRadius: 20,
    paddingHorizontal: 10,
    marginLeft: 10,
  },
  searchIcon: {
    marginRight: 5,
  },
  searchInput: {
    flex: 1,
    height: 40,
  },
  languageButton: {
    marginLeft: 10,
    padding: 10,
    backgroundColor: '#f0f0f0',
    borderRadius: 5,
  },
  languageText: {
    fontWeight: 'bold',
  },
  promoBanner: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: '#FFFBEB',
    padding: 20,
    margin: 15,
    borderRadius: 10,
  },
  promoImage: {
    width: 100,
    height: 100,
    marginRight: 15,
  },
  promoText: {
    fontSize: 22,
    fontWeight: 'bold',
    flexShrink: 1,
  },
  categoryTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    marginLeft: 15,
    marginBottom: 10,
  },
  categoryGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    justifyContent: 'space-around',
    marginHorizontal: 15,
  },
  tipsContainer: {
    marginTop: 10,
    marginBottom: 10,
  },
  tipsHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    paddingHorizontal: 14,
    marginBottom: 6,
  },
  tipsTitle: {
    fontSize: 14,
    fontWeight: '600',
    color: '#2E3A3F',
  },
  closeBtn: {
    fontSize: 16,
    color: '#999',
  },
  loadingContainer: {
    padding: 20,
    alignItems: 'center',
  },
  tipCard: {
    backgroundColor: '#E7F0ED',
    borderRadius: 10,
    padding: 12,
    marginHorizontal: 6,
    shadowColor: '#000',
    shadowOpacity: 0.05,
    shadowOffset: { width: 0, height: 1 },
    shadowRadius: 2,
    elevation: 1,
  },
  tipTitle: {
    fontSize: 12,
    fontWeight: '600',
    color: '#3A5A50',
    marginBottom: 4,
  },
  tipContent: {
    fontSize: 11,
    color: '#555',
    lineHeight: 14,
  },
  pagination: {
    flexDirection: 'row',
    justifyContent: 'center',
    marginTop: 6,
  },
  dot: {
    width: 5,
    height: 5,
    borderRadius: 2.5,
    backgroundColor: '#3A5A50',
    marginHorizontal: 3,
  },
});